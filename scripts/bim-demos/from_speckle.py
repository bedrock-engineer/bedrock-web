# /// script
# requires-python = ">=3.12"
# dependencies = ["bimpolars==0.2.0", "fast-simplification", "polars"]
# ///
"""Turns the Speckle models of the demos into one BIM DataFrame per site, in data/.

    uv run scripts/bim-demos/from_speckle.py <folder>

The folder holds a file `<model>.ndjson.gz` per Speckle model, as a Speckle server gives them at
`/objects/<project>/<root object>`: an object per line, after its id and a tab. The models were
copied from speckle.bedrock.engineer on 2026-12-29. This ran once: the
demos are built from data/, without Speckle.
"""

import gzip
import json
import sys
from collections.abc import Iterator
from pathlib import Path

import bimpolars as bim
import fast_simplification
import numpy as np
import polars as pl
from bimpolars.crs import CRSLike
from bimpolars.frame import model_frame
from bimpolars.mesh import Style, mesh_arrays, mesh_frame, styled_mesh

DATA = Path(__file__).parent / "data"
HONG_KONG = "EPSG:2326+5738"
# Its coordinates look like those of EPSG:2193, but the ground there is 200 to 500 m lower
WEKA_HILLS = bim.engineering_crs("Weka Hills")

# The Speckle models of each site, by the layer they are in the demo
SITES = {
    "hk-kaitak": (HONG_KONG, {"arch": "kt-arch", "gi": "kt-gi", "context": "kt-context"}),
    "nz-weka-hills": (
        WEKA_HILLS,
        {"ground-model": "wh-gm", "gi": "wh-gi", "tunnel": "wh-tunnel", "road": "wh-context"},
    ),
}
# Property sets with nothing about the element itself
LEFT_OUT = ["object", "properties.User Dictionary", "geometry", "geometry.domain"]
SIMPLIFY = {"wh-gm": 0.93}
"""The share of the triangles that a model can do without: the ground model has 3 million."""


def read_objects(path: Path) -> list[dict]:
    with gzip.open(path, "rt", encoding="utf-8") as lines:
        objects = [json.loads(line.partition("\t")[2]) for line in lines if line.strip()]
    root = next(o for o in objects if "renderMaterialProxies" in o)
    return [root, *(o for o in objects if o is not root)]


def layers(objects: list[dict]) -> dict[str, str]:
    """The path of the collections, in Rhino the layers, that each element is in."""
    by_id = {o["id"]: o for o in objects}

    def walk(collection: dict, path: list[str]) -> Iterator[tuple[str, str]]:
        for child in collection.get("elements") or []:
            if child["speckle_type"] == "reference":
                child = by_id[child["referencedId"]]
            if "Collection" in child["speckle_type"]:
                yield from walk(child, [*path, child["name"]])
            else:
                yield child.get("applicationId") or child["id"], "::".join(path)

    return dict(walk(objects[0], []))


def simplify(bimdf: pl.DataFrame, share: float) -> pl.DataFrame:
    """The same elements with fewer triangles. They must have one material each."""
    meshes = mesh_arrays(bimdf["mesh"])
    materials = bimdf["mesh"].ext.storage().struct.field("primitives").list.first()
    sources = []
    for i, material in enumerate(materials.struct.field("material")):
        vertices = meshes.vertices[slice(*meshes.vertex_offsets[i : i + 2])]
        faces = meshes.faces[slice(*meshes.face_offsets[i : i + 2])]
        origin = vertices.mean(axis=0)
        points, triangles = fast_simplification.simplify(
            vertices - origin, faces.astype(np.int32), share
        )
        *color, opacity = material["base_color"]
        srgb = [12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055 for c in color]
        style = Style(material["name"], (*srgb, opacity))
        none = np.zeros(len(triangles), dtype=np.int64)
        sources.append(styled_mesh(points + origin, triangles, none, [style]))
    print(f"  {len(meshes.faces)} triangles to {sum(len(s.faces) for s in sources)}")
    return model_frame(bimdf.with_columns(mesh_frame(sources, unit=1)), bim.bim_crs(bimdf))


def read_model(folder: Path, layer: str, model: str, crs: CRSLike) -> pl.DataFrame:
    objects = read_objects(folder / f"{model}.ndjson.gz")
    bimdf = bim.set_crs(bim.read_speckle(objects, name=model), crs)
    path = layers(objects)
    sets = [field.name for field in bimdf["properties"].dtype.fields]
    bimdf = bimdf.filter(pl.col("mesh").is_not_null()).with_columns(
        pl.lit(layer).alias("model"),
        pl.col("id").replace_strict(path, default=None).alias("layer"),
        pl.struct(pl.col("properties").struct.field(*[s for s in sets if s not in LEFT_OUT])).alias(
            "properties"
        ),
    )
    print(f"  {layer}: {bimdf.height} elements")
    return simplify(bimdf, SIMPLIFY[model]) if model in SIMPLIFY else bimdf


def merged(bimdfs: list[pl.DataFrame]) -> pl.DataFrame:
    """The models below each other, with the property sets of all of them."""
    sets: dict[str, dict[str, pl.DataType]] = {}
    for bimdf in bimdfs:
        for field in bimdf["properties"].dtype.fields:
            for value in field.dtype.fields:
                sets.setdefault(field.name, {}).setdefault(value.name, value.dtype)
    dtype = pl.Struct({name: pl.Struct(values) for name, values in sets.items()})
    return bim.concat(
        [bimdf.with_columns(pl.col("properties").cast(dtype, strict=False)) for bimdf in bimdfs],
        how="diagonal",
    )


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    DATA.mkdir(exist_ok=True)
    for site, (crs, models) in SITES.items():
        print(site)
        bimdf = merged([read_model(folder, *model, crs) for model in models.items()])
        file = DATA / f"{site}.parquet"
        bim.write_parquet(bimdf, file, compression="zstd", compression_level=19)
        print(f"  {file.stat().st_size / 1e6:.1f} MB")

# /// script
# requires-python = ">=3.12"
# dependencies = ["bimpolars==0.2.0", "kijkdoos==0.1.2", "polars"]
# ///
"""Writes what the 3D pages load, from the BIM DataFrames in data/.

    uv run scripts/bim-demos/build.py

Every layer of src/data/scenes.ts gets a gzipped glb in public/models/<scene>/, with the ids of its
elements as node names, and elements.json has the properties to show for a clicked element.
"""

import gzip
import json
import shutil
from pathlib import Path

import bimpolars as bim
import polars as pl
from kijkdoos import to_glb

DATA = Path(__file__).parent / "data"
PUBLIC = Path(__file__).parents[2] / "public" / "models"

path = pl.col("layer").str.split("::")
properties = pl.col("properties").struct.field("properties").struct
depth_to_top = properties.field("depth_to_top").cast(pl.Float64)
depth_to_base = properties.field("depth_to_base").cast(pl.Float64)
volume = pl.col("properties").struct.field("properties.volume").struct.field("value")


def layer(bimdf: pl.DataFrame, name: str, where: pl.Expr, title: pl.Expr, **show: pl.Expr):
    """One layer of a scene: which elements, and what a click on one tells."""
    rows = bimdf.filter(where).with_columns(title.alias("title"))
    return name, rows, rows.select("title", *(value.alias(key) for key, value in show.items()))


def metres(value: pl.Expr) -> pl.Expr:
    return pl.format("{} m", value.round(2))


def kai_tak(bimdf: pl.DataFrame):
    model = pl.col("model")
    # Revit's levels, categories and types were the layers of the Rhino file
    is_leveled = path.list.len() == 5
    yield layer(
        bimdf,
        "building",
        model == "arch",
        path.list.get(-1),
        Category=path.list.get(-2),
        Level=pl.when(is_leveled).then(path.list.get(2, null_on_oob=True)),
    )
    yield layer(
        bimdf,
        "spt",
        pl.col("layer") == "gi::spt",
        pl.format("SPT N-value: {}", properties.field("ISPT_NVAL")),
        Borehole=properties.field("HOLE_ID"),
        Depth=metres(depth_to_top),
    )
    yield layer(
        bimdf,
        "weathering",
        pl.col("layer") == "gi::weathering",
        pl.format("Weathering grade: {}", properties.field("WETH_GRAD")),
        Borehole=properties.field("HOLE_ID"),
        Top=metres(depth_to_top),
        Base=metres(depth_to_base),
    )
    yield layer(bimdf, "site", pl.col("layer") == "context::site", pl.lit("Site"))
    yield layer(
        bimdf,
        "tunnels",
        pl.col("layer").is_in(["context::kai-tak-tunnel", "context::central-kowloon-route"]),
        path.list.get(-1).str.replace_all("-", " ").str.to_titlecase(),
    )
    yield layer(
        bimdf, "surroundings", pl.col("layer") == "context::buildings", pl.lit("Building")
    )


def weka_hills(bimdf: pl.DataFrame):
    model = pl.col("model")
    unit = path.list.get(-1)
    ground = bimdf.filter(model == "ground-model")
    for name in ground.select(unit).to_series().unique(maintain_order=True):
        yield layer(
            ground,
            name,
            unit == name,
            pl.lit(name.replace("-", " ").capitalize()),
            Volume=pl.format("{} million m³", (volume / 1e6).round(1)),
        )
    yield layer(
        bimdf,
        "boreholes",
        model == "gi",
        properties.field("Simple_Lith"),
        Borehole=properties.field("HoleID"),
        Top=metres(depth_to_top),
        Base=metres(depth_to_base),
        Description=properties.field("Description"),
    )
    yield layer(bimdf, "tunnel", model == "tunnel", pl.lit("Tunnel"))
    yield layer(bimdf, "road", model == "road", pl.lit("Road corridor"))


for scene, layers in {"hk-kaitak": kai_tak, "nz-weka-hills": weka_hills}.items():
    # The number of the row is the id in the browser: shorter than the ids of Revit and Rhino
    bimdf = bim.read_parquet(DATA / f"{scene}.parquet").with_row_index("row")
    out = PUBLIC / scene
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    elements = {}
    for name, rows, shown in layers(bimdf):
        ids = rows["row"].cast(pl.String)
        glb = to_glb(rows.with_columns(ids.alias("id")))
        file = out / f"{name}.glb.gzip"
        file.write_bytes(gzip.compress(glb, mtime=0))
        elements |= {
            i: {key: value for key, value in row.items() if value is not None}
            for i, row in zip(ids, shown.to_dicts(), strict=True)
        }
        print(f"{scene}/{name}: {rows.height} elements, {file.stat().st_size / 1e3:.0f} kB")
    text = json.dumps(elements, ensure_ascii=False, separators=(",", ":"))
    (out / "elements.json").write_text(text, encoding="utf-8")

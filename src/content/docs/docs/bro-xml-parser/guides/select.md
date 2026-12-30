---
title: Read only some fields
description: Pass a select mask to read only the fields you need, which is much faster on large documents.
sidebar:
  order: 3
---

A BRO document can be large: a BHR-GT with laboratory analysis runs to several
megabytes. When you need only a few fields, pass `select` to the parse function.
The parser then reads only those fields and skips the rest of the document
altogether. Reading the fields of a viewer from a 5 MB BHR-GT takes about a
quarter of the time of reading it whole.

```typescript
import { parseCPT } from "@bedrock-engineer/bro-xml-parser";

const cpt = parseCPT(xmlText, {
  select: {
    broId: true,
    deliveredLocation: { location: true },
    conePenetrometerSurvey: {
      qualityClass: true,
      trajectory: { finalDepth: true },
    },
  },
});

cpt.broId; // "CPT000000099543"
cpt.deliveredLocation.location; // { x: 170112.2, y: 486406.5, epsg: "EPSG:28992" }
cpt.conePenetrometerSurvey.trajectory.finalDepth; // 7.439
```

The mask has the shape of the type. `true` takes a field whole; an object takes
some of its fields. For an array, the object applies to each item, so
`{ conePenetrationTest: { cptResult: true } }` takes every measurement row and
`{ descriptiveBoreholeLog: { layer: { upperBoundary: true, lowerBoundary: true } } }`
takes the boundaries of every layer. A `Coded`, `Measure` or `Location` is
always taken whole.

The result is typed from the mask: it has the fields you selected and no others,
so reaching for one you did not select is a type error, and so is a misspelled
field in the mask. `broType` and `meta` are always there.

## Keeping a mask in a constant

A mask written inline is checked against the type of the parse function. To
keep one in a constant, check it with `satisfies Mask<…>`, so it keeps its
literal shape and the result stays typed:

```typescript
import { parseBHRGT, type BHRGTObject, type Mask } from "@bedrock-engineer/bro-xml-parser";

const layers = {
  broId: true,
  boreholeSampleDescription: {
    descriptiveBoreholeLog: {
      layer: { upperBoundary: true, lowerBoundary: true, soil: { geotechnicalSoilName: true } },
    },
  },
} satisfies Mask<BHRGTObject>;

const bore = parseBHRGT(xmlText, { select: layers });
```

## Naming and flattening

`select` decides what is read, not how it is named. To flatten the result or
give fields your own names, map it in plain TypeScript:

```typescript
const logs = bore.boreholeSampleDescription?.descriptiveBoreholeLog ?? [];

const rows = logs.flatMap((log) =>
  log.layer.map((layer) => ({
    top: layer.upperBoundary,
    bottom: layer.lowerBoundary,
    soil: layer.soil?.geotechnicalSoilName?.code ?? null,
  })),
);
// [{ top: 0, bottom: 0.1, soil: "zwakZandigeKlei" }, { top: 0.1, bottom: 0.2, soil: "zand" }, …]
```

---
title: Overview
description: API reference for @bedrock-engineer/bro-xml-parser.
sidebar:
  order: 1
---

The pages under **API** are generated from the library's TypeScript source and
its doc comments. This page lists the entry points and what each exports.

## Parse functions

Each parse function takes the XML text and, optionally, a
[`select`](/docs/bro-xml-parser/guides/select/) mask.

| Function                    | Returns     | Reads                                   |
| --------------------------- | ----------- | --------------------------------------- |
| `parse(xml)`                | `BROData`   | any of the five, detected from the namespace |
| `parseCPT(xml, { select }?)`   | `CPTData`   | a cone penetration test                 |
| `parseBHRGT(xml, { select }?)` | `BHRGTData` | a geotechnical borehole                 |
| `parseBHRG(xml, { select }?)`  | `BHRGData`  | a geological borehole                   |
| `parseGMW(xml, { select }?)`   | `GMWData`   | a groundwater monitoring well           |
| `parseGLD(xml, { select }?)`   | `GLDData`   | a groundwater level dossier             |

## Entry points

| Import                                             | Exports                                                       |
| -------------------------------------------------- | ------------------------------------------------------------- |
| `@bedrock-engineer/bro-xml-parser`                 | the parse functions, types, `*_UNITS`, `BROParseError`, `SUPPORTED_VERSIONS` |
| `@bedrock-engineer/bro-xml-parser/browser`         | the same, reading with the native DOM                         |
| `@bedrock-engineer/bro-xml-parser/xmldom`          | the same, reading with `@xmldom/xmldom` and `xpath`           |
| `@bedrock-engineer/bro-xml-parser/reference-codes` | `describe` and the reference code tables                      |
| `@bedrock-engineer/bro-xml-parser/colors`          | `getSoilColor`, `BRO_SOIL_COLORS`                             |

The bare package name resolves to `/browser` or `/xmldom` by export condition;
see [Getting started](/docs/bro-xml-parser/getting-started/#the-same-import-everywhere).

## Types

`CPTObject`, `BHRGTObject`, `BHRGObject`, `GMWObject` and `GLDObject` are the
root objects of each BRO type, and the objects inside them are under the
namespaces `CPT`, `BHRGT`, `BHRG`, `GMW` and `GLD` (`CPT.Trajectory`,
`BHRGT.Layer`, `GLD.MeasureTVP`). `CPTData` and the other `*Data` types add
`broType` and `meta` to the root object. The value types are `Coded`,
`Measure`, `Location` and `VoidReason`.

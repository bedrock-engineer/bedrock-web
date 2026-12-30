---
title: Units, codes and locations
description: How the parser gives numbers and their units, BRO codes and their descriptions, locations and soil colours.
sidebar:
  order: 2
---

BRO XML attaches a unit to a number, a code list to a code and a coordinate
reference system to a location. The parser keeps each of these with its value,
or, where BRO fixes it, tells you where to look it up.

## Numbers and units

BRO fixes the unit of most quantities: a penetration length is in metres, a cone
resistance in MPa, a cone diameter in millimetres. Those parse to a plain number
in that unit, and the doc comment of the field names it. The `*_UNITS` exports
give the same units at runtime, in the shape of the data, so an app can label a
column or an export:

```typescript
import { parseCPT, CPT_UNITS } from "@bedrock-engineer/bro-xml-parser";

const cone = parseCPT(xmlText).conePenetrometerSurvey.conePenetrometer;

cone.coneDiameter; // 44
CPT_UNITS.conePenetrometerSurvey.conePenetrometer.coneDiameter; // "mm"
```

An array's unit map describes its items, so the units of the CPT measurements
are under `CPT_UNITS.conePenetrometerSurvey.conePenetrationTest.cptResult`, by
column name. There is one map per BRO type: `CPT_UNITS`, `BHRGT_UNITS`,
`BHRG_UNITS`, `GMW_UNITS` and `GLD_UNITS`.

A number in another unit than the one BRO fixes is not converted. It parses to
`null`, with a warning, so a number is never in another unit than its field
says.

Where BRO lets the document choose the unit, the value is a `Measure`,
`{ value, uom }`, with the unit the document gives. The points of a GLD time
series are the main case:

```typescript
point.value; // { value: 26.781, uom: "m" }
```

## Codes

Many BRO fields take a code from a list: a quality class, a soil name, a
positioning method. They parse to a `Coded`, the `code` with the `codeSpace` the
document declares for it:

```typescript
cpt.conePenetrometerSurvey.qualityClass;
// { code: "klasse2", codeSpace: "urn:bro:cpt:QualityClass" }
```

Codes are camelCase Dutch, some readable (`"zwakZandigeKlei"`), some not
(`"ISO19901d8v2014"`). BRO publishes a description for each, and `describe`
returns it:

```typescript
import { describe } from "@bedrock-engineer/bro-xml-parser/reference-codes";

describe(cpt.conePenetrometerSurvey.qualityClass);
// "Klasse 2 volgens volgens de bij 'sondeernorm' opgegeven norm"

describe(layer.soil?.geotechnicalSoilName);
// "Fijne minerale grond die zich gedraagt als klei, zichtbaar en nauwelijks voelbaar zand …"
```

`describe` looks the code up in the list its `codeSpace` names, so it never has
to guess which list a code is from. It returns `null` for `null` and for a code
it does not know. The descriptions are in their own entry point,
`/reference-codes`, so an app that does not show them does not ship them.

:::note
The lookup tables are generated from the
[BRO reference codes API](https://publiek.broservices.nl/bro/refcodes/v1/codes)
and cover the code lists of all five BRO types. The per-list tables and the
`CODES_BY_DOMAIN` index are exported from `/reference-codes` too.
:::

## Locations

A location is a `Location`, `{ x, y, epsg }`. The coordinates are in the order
of the axes `x` easting and `y` northing for RD (`EPSG:28992`), and `x`
longitude and `y` latitude for ETRS89 and WGS84, whatever the order in the
document:

```typescript
cpt.deliveredLocation.location; // { x: 170112.2, y: 486406.5, epsg: "EPSG:28992" }
cpt.standardizedLocation.location; // { x: 5.60907955, y: 52.36533659, epsg: "EPSG:4258" }
```

`deliveredLocation` is the location as it was delivered to BRO.
`standardizedLocation` is the same point in ETRS89, which BRO adds, so it is
the one to use when you put documents from different sources on one map.

## Soil colours

The colours BRO uses to draw soil layers are in the `/colors` entry point.
`getSoilColor` takes a layer's colour code and returns a hex colour:

```typescript
import { getSoilColor } from "@bedrock-engineer/bro-xml-parser/colors";

getSoilColor(layer.soil?.colour); // "#5b422d", or null
getSoilColor(layer.soil?.colour, "#cccccc"); // with a fallback
```

`BRO_SOIL_COLORS` is the table itself, keyed by colour code.

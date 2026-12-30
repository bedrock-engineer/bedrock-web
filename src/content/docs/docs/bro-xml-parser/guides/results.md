---
title: Read parsed results
description: The shape of parsed CPT, BHR-GT, BHR-G, GMW and GLD documents.
sidebar:
  order: 1
---

A parsed document has the structure BRO gives it, with BRO's own field names.
The types are generated from BRO's XSDs: each object is an interface named after
its XSD type, such as `CPT.DeliveredLocation`, `BHRGT.Layer` or
`GMW.MonitoringTube`, and the root objects are `CPTObject`, `BHRGTObject`,
`BHRGObject`, `GMWObject` and `GLDObject`. Your editor completes the fields, and
the doc comment of each field gives BRO's definition and, for a number, its unit.

:::note
The types come from the object schemas of
[bedrock-parsers](https://github.com/bedrock-engineer/bedrock-parsers), whose
Python parser reads BRO with the same rules and gives the same output.
:::

## Common fields

Every BRO type starts with the fields of the registration: `broId`, the
accountable and responsible parties, `qualityRegime`, `deliveryContext` and
`registrationHistory`. All but GLD also have the location: `deliveredLocation`
as the source gave it, `standardizedLocation` in ETRS89, and
`deliveredVerticalPosition` with the vertical datum and offset.

```typescript
const cpt = parseCPT(xmlText);

cpt.deliveredLocation.location; // { x: 170112.2, y: 486406.5, epsg: "EPSG:28992" }
cpt.registrationHistory.registrationStatus.code; // "voltooid"
```

A field is typed `| null` only where BRO allows it to be missing, and an array
is empty when there are no items. A document that lacks a value BRO requires is
refused; see [Errors and warnings](/docs/bro-xml-parser/guides/errors/).

## CPT

The survey is `conePenetrometerSurvey`: the cone, the trajectory, the quality
class and the test itself. The measurements are the rows of
`conePenetrationTest.cptResult`, in the order of the document. Each row has
every column BRO defines, and a column the cone did not measure is `null`.

```typescript
const survey = cpt.conePenetrometerSurvey;

survey.conePenetrometer.coneDiameter; // 44 (mm)
survey.trajectory.finalDepth; // 7.439 (m)

for (const row of survey.conePenetrationTest.cptResult) {
  row.penetrationLength; // 0.02 (m)
  row.coneResistance; // 2.708 (MPa)
  row.localFriction; // 0.03 (MPa)
  row.porePressureU2; // null when not measured
}
```

A CPT can pause at a depth to record how the pore pressure dissipates. Each
pause is an item of `dissipationTest`, with its `penetrationLength` and its rows
in `disResult`:

```typescript
for (const test of survey.dissipationTest) {
  test.penetrationLength; // 20.1 (m)
  test.disResult[0]; // { elapsedTime: 1, coneResistance: 19.3, porePressureU2: 0.141, … }
}
```

## BHR-GT

A geotechnical borehole has the drilling in `boring`, the description of the
soil in `boreholeSampleDescription` and the laboratory analysis in
`boreholeSampleAnalysis`. The description holds one or more
`descriptiveBoreholeLog`s, and each log its `layer`s from the top down. A layer
has its boundaries, in metres below the reference point, and its `soil`:

```typescript
const bore = parseBHRGT(xmlText);
const description = bore.boreholeSampleDescription;

bore.boring.finalDepthBoring; // 2.3 (m)

if (!description) throw new Error(`${bore.broId} has no sample description`);

for (const log of description.descriptiveBoreholeLog) {
  for (const layer of log.layer) {
    layer.upperBoundary; // 0 (m)
    layer.lowerBoundary; // 0.1 (m)
    layer.soil?.geotechnicalSoilName; // { code: "zwakZandigeKlei", codeSpace: "urn:bro:bhrgt:GeotechnicalSoilName" }
  }
}
```

The description and the analysis are each `null` when the borehole has none. A
layer is soil or a special material, so `soil` can be `null`; such a layer has
`specialMaterial` instead.

The laboratory analysis lists the `investigatedInterval`s, each with the determinations made on that
depth range: water content, particle size distribution, consistency limits,
permeability, settlement, shear tests and others. A determination that was not
performed is `null`.

```typescript
for (const interval of bore.boreholeSampleAnalysis?.investigatedInterval ?? []) {
  interval.beginDepth; // 1.65 (m)
  interval.endDepth; // 1.75 (m)
  interval.waterContentDetermination?.determinationResult[0].waterContent; // 98.6 (%)
}
```

## BHR-G

A geological borehole has the same outline as a BHR-GT, with BRO's geological
fields: a layer's soil can be named by `soilNameNEN5104`, `geologicalSoilName`
and others, and the layer itself has `structure`, `verticalTrend`,
`layerComponent` and so on.

```typescript
const bore = parseBHRG(xmlText);
const layer = bore.boreholeSampleDescription?.descriptiveBoreholeLog[0].layer[0];

layer?.soil?.soilNameNEN5104?.code; // "zwakZandigeLeem"
layer?.rooted; // "onbekend"
```

Some answers are not booleans: `anthropogenic`, `rooted` and
`continuouslySampled` are `"ja"`, `"nee"` or `"onbekend"`, because BRO allows
"unknown" there.

## GMW

A groundwater monitoring well has its construction at the top level
(`wellHeadProtector`, `groundLevelStable`, …) and its tubes in
`monitoringTube`, each with the screen and its position relative to NAP:

```typescript
const well = parseGMW(xmlText);

for (const tube of well.monitoringTube) {
  tube.tubeNumber; // 1
  tube.tubeTopPosition; // 3.6 (m)
  tube.screen.screenTopPosition; // -2.48 (m)
  tube.screen.screenBottomPosition; // -3.48 (m)
}
```

The events in the life of the well are in `wellHistory`.

## GLD

A groundwater level dossier names its well and tube in `monitoringPoint` and
holds its measurements in `observation`. Each observation is a WaterML 2.0 time
series as BRO profiles it. The points are in `result.point`, each a time, a
`Measure` and the quality control of that point. The status and type of the
observation are in its `metadata`, which, like a point's, the document may leave
out.

```typescript
const dossier = parseGLD(xmlText);

for (const observation of dossier.observation) {
  observation.metadata?.status; // "urn:bro:gld:StatusCode:voorlopig"
  for (const point of observation.result.point) {
    point.time; // "2021-10-11T01:00:00+02:00"
    point.value; // { value: 26.781, uom: "m" }
    point.metadata?.qualifier[0].value; // "goedgekeurd"
  }
}
```

## Dates

Dates and times are ISO 8601 strings, as precise as the document gives them:
`"2019-04-15"`, `"2019"` or `"2019-04-17T13:25:00+02:00"`. Converting one to a
`Date` would invent the precision a year-only date does not have. Where BRO lets
a date be unknown, it can be `{ voidReason }` instead.

For the full list of fields, see the [API reference](/docs/bro-xml-parser/reference/).

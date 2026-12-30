---
title: ConePenetrometerSurvey
prev: false
next: false
editUrl: false
---

# Interface: ConePenetrometerSurvey

Defined in: [src/object-schema/generated/cpt.ts:1321](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1321)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="type"></a> `type` | `string` \| `null` | - | [src/object-schema/generated/cpt.ts:1322](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1322) |
| <a id="sampledfeature"></a> `sampledFeature` | (`string` \| `null`)[] | - | [src/object-schema/generated/cpt.ts:1323](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1323) |
| <a id="relatedobservation"></a> `relatedObservation` | [`OM_Observation`](/docs/bro-xml-parser/reference/api/interfaces/cptom_observation/)[] | - | [src/object-schema/generated/cpt.ts:1324](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1324) |
| <a id="relatedsamplingfeature"></a> `relatedSamplingFeature` | [`SamplingFeatureComplex`](/docs/bro-xml-parser/reference/api/interfaces/cptsamplingfeaturecomplex/)[] | - | [src/object-schema/generated/cpt.ts:1325](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1325) |
| <a id="parameter"></a> `parameter` | [`NamedValue`](/docs/bro-xml-parser/reference/api/interfaces/cptnamedvalue/)[] | - | [src/object-schema/generated/cpt.ts:1326](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1326) |
| <a id="dissipationtestperformed"></a> `dissipationTestPerformed` | `boolean` | - | [src/object-schema/generated/cpt.ts:1327](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1327) |
| <a id="finalprocessingdate"></a> `finalProcessingDate` | `string` \| [`VoidReason`](/docs/bro-xml-parser/reference/api/general/voidreason/)\<`"onbekend"`\> | - | [src/object-schema/generated/cpt.ts:1328](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1328) |
| <a id="cptmethod"></a> `cptMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:cpt:CPTMethod`. | [src/object-schema/generated/cpt.ts:1330](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1330) |
| <a id="qualityclass"></a> `qualityClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:cpt:QualityClass`. | [src/object-schema/generated/cpt.ts:1332](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1332) |
| <a id="stopcriterion"></a> `stopCriterion` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:cpt:StopCriterion`. | [src/object-schema/generated/cpt.ts:1334](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1334) |
| <a id="sensorazimuth"></a> `sensorAzimuth` | `number` \| `null` | In deg. | [src/object-schema/generated/cpt.ts:1336](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1336) |
| <a id="trajectory"></a> `trajectory` | [`Trajectory`](/docs/bro-xml-parser/reference/api/interfaces/cpttrajectory/) | - | [src/object-schema/generated/cpt.ts:1337](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1337) |
| <a id="conepenetrometer"></a> `conePenetrometer` | [`ConePenetrometer`](/docs/bro-xml-parser/reference/api/interfaces/cptconepenetrometer/) | - | [src/object-schema/generated/cpt.ts:1338](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1338) |
| <a id="conepenetrationtest"></a> `conePenetrationTest` | [`ConePenetrationTest`](/docs/bro-xml-parser/reference/api/interfaces/cptconepenetrationtest/) | - | [src/object-schema/generated/cpt.ts:1339](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1339) |
| <a id="dissipationtest"></a> `dissipationTest` | [`DissipationTest`](/docs/bro-xml-parser/reference/api/interfaces/cptdissipationtest/)[] | - | [src/object-schema/generated/cpt.ts:1340](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1340) |
| <a id="procedure"></a> `procedure` | [`Processing`](/docs/bro-xml-parser/reference/api/interfaces/cptprocessing/) | - | [src/object-schema/generated/cpt.ts:1341](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1341) |
| <a id="parameters"></a> `parameters` | [`Parameters`](/docs/bro-xml-parser/reference/api/interfaces/cptparameters/) | - | [src/object-schema/generated/cpt.ts:1342](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1342) |

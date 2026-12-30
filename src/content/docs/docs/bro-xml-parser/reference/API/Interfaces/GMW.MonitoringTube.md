---
title: MonitoringTube
prev: false
next: false
editUrl: false
---

# Interface: MonitoringTube

Defined in: [src/object-schema/generated/gmw.ts:829](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L829)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="tubenumber"></a> `tubeNumber` | `number` | - | [src/object-schema/generated/gmw.ts:830](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L830) |
| <a id="tubetype"></a> `tubeType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:gmw:TubeType`. | [src/object-schema/generated/gmw.ts:832](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L832) |
| <a id="artesianwellcappresent"></a> `artesianWellCapPresent` | `string` | - | [src/object-schema/generated/gmw.ts:833](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L833) |
| <a id="sedimentsumppresent"></a> `sedimentSumpPresent` | `string` | - | [src/object-schema/generated/gmw.ts:834](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L834) |
| <a id="numberofgeoohmcables"></a> `numberOfGeoOhmCables` | `number` | - | [src/object-schema/generated/gmw.ts:835](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L835) |
| <a id="tubetopdiameter"></a> `tubeTopDiameter` | `number` \| `null` | In mm. | [src/object-schema/generated/gmw.ts:837](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L837) |
| <a id="variablediameter"></a> `variableDiameter` | `string` | - | [src/object-schema/generated/gmw.ts:838](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L838) |
| <a id="tubestatus"></a> `tubeStatus` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:gmw:TubeStatus`. | [src/object-schema/generated/gmw.ts:840](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L840) |
| <a id="tubetopposition"></a> `tubeTopPosition` | `number` \| `null` | In m. | [src/object-schema/generated/gmw.ts:842](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L842) |
| <a id="tubetoppositioningmethod"></a> `tubeTopPositioningMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | - | [src/object-schema/generated/gmw.ts:843](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L843) |
| <a id="tubepartinserted"></a> `tubePartInserted` | `boolean` \| `null` | - | [src/object-schema/generated/gmw.ts:844](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L844) |
| <a id="tubeinuse"></a> `tubeInUse` | `string` \| `null` | - | [src/object-schema/generated/gmw.ts:845](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L845) |
| <a id="materialused"></a> `materialUsed` | [`MaterialUsed`](/docs/bro-xml-parser/reference/api/interfaces/gmwmaterialused/) | - | [src/object-schema/generated/gmw.ts:846](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L846) |
| <a id="screen"></a> `screen` | [`Screen`](/docs/bro-xml-parser/reference/api/interfaces/gmwscreen/) | - | [src/object-schema/generated/gmw.ts:847](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L847) |
| <a id="plaintubepart"></a> `plainTubePart` | [`PlainTubePart`](/docs/bro-xml-parser/reference/api/interfaces/gmwplaintubepart/) | - | [src/object-schema/generated/gmw.ts:848](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L848) |
| <a id="sedimentsump"></a> `sedimentSump` | [`SedimentSump`](/docs/bro-xml-parser/reference/api/interfaces/gmwsedimentsump/) \| `null` | - | [src/object-schema/generated/gmw.ts:849](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L849) |
| <a id="insertedpart"></a> `insertedPart` | [`InsertedPart`](/docs/bro-xml-parser/reference/api/interfaces/gmwinsertedpart/) \| `null` | - | [src/object-schema/generated/gmw.ts:850](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L850) |
| <a id="geoohmcable"></a> `geoOhmCable` | [`GeoOhmCable`](/docs/bro-xml-parser/reference/api/interfaces/gmwgeoohmcable/)[] | - | [src/object-schema/generated/gmw.ts:851](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gmw.ts#L851) |

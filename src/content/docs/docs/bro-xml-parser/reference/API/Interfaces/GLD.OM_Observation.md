---
title: OM_Observation
prev: false
next: false
editUrl: false
---

# Interface: OM\_Observation

Defined in: [src/object-schema/generated/gld.ts:512](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L512)

## Properties

| Property | Type | Defined in |
| ------ | ------ | ------ |
| <a id="id"></a> `id` | `string` \| `null` | [src/object-schema/generated/gld.ts:513](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L513) |
| <a id="type"></a> `type` | `string` \| `null` | [src/object-schema/generated/gld.ts:514](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L514) |
| <a id="metadata"></a> `metadata` | [`ObservationMetadata`](/docs/bro-xml-parser/reference/api/interfaces/gldobservationmetadata/) \| `null` | [src/object-schema/generated/gld.ts:515](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L515) |
| <a id="relatedobservation"></a> `relatedObservation` | [`ObservationContext`](/docs/bro-xml-parser/reference/api/interfaces/gldobservationcontext/)[] | [src/object-schema/generated/gld.ts:516](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L516) |
| <a id="phenomenontime"></a> `phenomenonTime` | [`TimePeriod`](/docs/bro-xml-parser/reference/api/interfaces/gldtimeperiod/) | [src/object-schema/generated/gld.ts:517](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L517) |
| <a id="resulttime"></a> `resultTime` | [`TimeInstant`](/docs/bro-xml-parser/reference/api/interfaces/gldtimeinstant/) | [src/object-schema/generated/gld.ts:518](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L518) |
| <a id="validtime"></a> `validTime` | [`TimePeriod`](/docs/bro-xml-parser/reference/api/interfaces/gldtimeperiod/) \| `null` | [src/object-schema/generated/gld.ts:519](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L519) |
| <a id="procedure"></a> `procedure` | [`ObservationProcess`](/docs/bro-xml-parser/reference/api/interfaces/gldobservationprocess/) \| `null` | [src/object-schema/generated/gld.ts:520](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L520) |
| <a id="parameter"></a> `parameter` | [`NamedValue`](/docs/bro-xml-parser/reference/api/interfaces/gldnamedvalue/)[] | [src/object-schema/generated/gld.ts:521](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L521) |
| <a id="observedproperty"></a> `observedProperty` | `string` \| `null` | [src/object-schema/generated/gld.ts:522](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L522) |
| <a id="featureofinterest"></a> `featureOfInterest` | `string` \| `null` | [src/object-schema/generated/gld.ts:523](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L523) |
| <a id="result"></a> `result` | [`MeasurementTimeseries`](/docs/bro-xml-parser/reference/api/interfaces/gldmeasurementtimeseries/) | [src/object-schema/generated/gld.ts:524](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L524) |

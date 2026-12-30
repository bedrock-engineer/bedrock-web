---
title: ObservationProcess
prev: false
next: false
editUrl: false
---

# Interface: ObservationProcess

Defined in: [src/object-schema/generated/gld.ts:569](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L569)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="id"></a> `id` | `string` \| `null` | - | [src/object-schema/generated/gld.ts:570](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L570) |
| <a id="processtype"></a> `processType` | `string` | A defintion of the type of process used in the observation. This may be a Sensor, ManualMethod, Algorithm or Simulation (including models). | [src/object-schema/generated/gld.ts:572](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L572) |
| <a id="processreference"></a> `processReference` | `string` \| `null` | Reference to an external process definition. | [src/object-schema/generated/gld.ts:574](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L574) |
| <a id="parameter"></a> `parameter` | [`NamedValue`](/docs/bro-xml-parser/reference/api/interfaces/gldnamedvalue/)[] | A soft-typed parameter to allow arbitrary properties to be added to the description. This property uses the name-value type from ISO19156. | [src/object-schema/generated/gld.ts:576](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L576) |

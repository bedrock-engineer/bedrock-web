---
title: DeterminationStep
prev: false
next: false
editUrl: false
---

# Interface: DeterminationStep

Defined in: [src/object-schema/generated/bhrgt.ts:4731](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4731)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="stepnumber"></a> `stepNumber` | `number` | - | [src/object-schema/generated/bhrgt.ts:4732](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4732) |
| <a id="wetperformed"></a> `wetPerformed` | `boolean` \| `null` | - | [src/object-schema/generated/bhrgt.ts:4733](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4733) |
| <a id="swellobserved"></a> `swellObserved` | `boolean` \| `null` | - | [src/object-schema/generated/bhrgt.ts:4734](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4734) |
| <a id="strainpoint24hours"></a> `strainPoint24hours` | `number` \| `null` | In %. | [src/object-schema/generated/bhrgt.ts:4736](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4736) |
| <a id="steptype"></a> `stepType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:bhrgt:StepType`. | [src/object-schema/generated/bhrgt.ts:4738](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4738) |
| <a id="verticalstress"></a> `verticalStress` | `number` \| `null` | In kPa. | [src/object-schema/generated/bhrgt.ts:4740](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4740) |
| <a id="deformationrate"></a> `deformationRate` | `number` \| `null` | In mm/h. | [src/object-schema/generated/bhrgt.ts:4742](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4742) |
| <a id="heightchangeduringsettlement"></a> `heightChangeDuringSettlement` | [`HeightAtSpecificState`](/docs/bro-xml-parser/reference/api/interfaces/bhrgtheightatspecificstate/)[] | - | [src/object-schema/generated/bhrgt.ts:4743](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4743) |
| <a id="stresschangeduringsettlement"></a> `stressChangeDuringSettlement` | [`StressAtSpecificSettlement`](/docs/bro-xml-parser/reference/api/interfaces/bhrgtstressatspecificsettlement/)[] | - | [src/object-schema/generated/bhrgt.ts:4744](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4744) |

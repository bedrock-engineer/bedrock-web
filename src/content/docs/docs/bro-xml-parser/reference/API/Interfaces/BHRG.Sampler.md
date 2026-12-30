---
title: Sampler
prev: false
next: false
editUrl: false
---

# Interface: Sampler

Defined in: [src/object-schema/generated/bhrg.ts:8771](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8771)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="samplertype"></a> `samplerType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Het apparaat dat gebruikt is voor het nemen van kernen en steekmonsters getypeerd naar de onderdelen die de kwaliteit van de bemonstering beïnvloeden. Code list `urn:bro:bhrg:SamplerType`. | [src/object-schema/generated/bhrg.ts:8777](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8777) |
| <a id="samplecontainerdiameter"></a> `sampleContainerDiameter` | `number` \| `null` | De inwendige diameter van het deel van het apparaat waarin het monster wordt opgevangen. In mm. | [src/object-schema/generated/bhrg.ts:8783](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8783) |
| <a id="samplecontainerlength"></a> `sampleContainerLength` | `number` \| `null` | De lengte van het deel van het apparaat waarin het monster wordt opgevangen. In m. | [src/object-schema/generated/bhrg.ts:8789](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8789) |
| <a id="cuttingshoeinsidediameter"></a> `cuttingShoeInsideDiameter` | `number` \| `null` | De kleinste diameter van de doorgang voor het monster aan de onderzijde van het apparaat, bij volledig openstaande vanger. In mm. | [src/object-schema/generated/bhrg.ts:8795](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8795) |
| <a id="stockingused"></a> `stockingUsed` | `boolean` \| `null` | De aanduiding die aangeeft of het deel van het apparaat waarin het monster wordt opgevangen van binnen bekleed is met een kous. | [src/object-schema/generated/bhrg.ts:8797](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8797) |
| <a id="rightangledcuttingshoe"></a> `rightAngledCuttingShoe` | `boolean` \| `null` | De aanduiding die aangeeft of het apparaat een haakse steekmond heeft. | [src/object-schema/generated/bhrg.ts:8799](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8799) |
| <a id="taperangle"></a> `taperAngle` | `number` \| `null` | De hoek die de snijrand maakt met de lengteas van het apparaat. In deg. | [src/object-schema/generated/bhrg.ts:8805](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8805) |
| <a id="cuttingshoeoutsidediameter"></a> `cuttingShoeOutsideDiameter` | `number` \| `null` | De grootste uitwendige diameter van de steekmond. In mm. | [src/object-schema/generated/bhrg.ts:8811](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8811) |
| <a id="lubricationfluidused"></a> `lubricationFluidUsed` | `boolean` \| `null` | De aanduiding die aangeeft of er in een core-barrel of steekbus een vloeistof is gebruikt om de bemonstering te vergemakkelijken. Een steunvloeistof verlaagt de wrijving in het apparaat tijdens bemonstering en zorgt voor horizontale stabiliteit na bemonstering. Wanneer het apparaat een Begemann-steekbus is, wordt altijd een steunvloeistof gebruikt. Bij andere typen steekapparaten is dat nooit het geval. | [src/object-schema/generated/bhrg.ts:8817](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8817) |
| <a id="corecatcherpresent"></a> `coreCatcherPresent` | `boolean` \| `null` | De aanduiding die aangeeft of het apparaat voorzien is van een onderdeel dat moet voorkomen dat het monster uit het apparaat valt; het onderdeel wordt een monster- of een kernvanger genoemd. | [src/object-schema/generated/bhrg.ts:8819](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8819) |
| <a id="pistonpresent"></a> `pistonPresent` | `boolean` \| `null` | De aanduiding die aangeeft of het apparaat aan de bovenzijde voorzien is van een passieve zuiger. Een zuiger dient om de bemonstering te vergemakkelijken en helpt het monster in het apparaat te houden en beperkt het risico op verstoring. De zuiger staat tijdens monstername op een vaste positie. | [src/object-schema/generated/bhrg.ts:8825](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8825) |

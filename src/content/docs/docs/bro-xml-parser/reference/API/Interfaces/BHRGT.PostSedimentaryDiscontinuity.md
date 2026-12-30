---
title: PostSedimentaryDiscontinuity
prev: false
next: false
editUrl: false
---

# Interface: PostSedimentaryDiscontinuity

Defined in: [src/object-schema/generated/bhrgt.ts:4867](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4867)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="begindepth"></a> `beginDepth` | `number` | De diepte waarop de discontinuïteit begint. In m. | [src/object-schema/generated/bhrgt.ts:4873](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4873) |
| <a id="enddepth"></a> `endDepth` | `number` | De diepte waarop de discontinuïteit eindigt. In m. | [src/object-schema/generated/bhrgt.ts:4879](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4879) |
| <a id="inrock"></a> `inRock` | `boolean` | De aanduiding die aangeeft of de discontinuïteit al dan niet in het gesteente waargenomen is. De gegevens van discontinuïteiten in gesteente verschillen van die in grond. De achterliggende reden is dat in gesteente meer eigenschappen worden vastgelegd om een goed beeld te kunnen krijgen van de mate waarin de eigenschappen van de ondergrond worden beïnvloed. | [src/object-schema/generated/bhrgt.ts:4885](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4885) |
| <a id="discontinuitytype"></a> `discontinuityType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De typering van het vlak dat de laagopbouw verstoort naar oorsprong. | [src/object-schema/generated/bhrgt.ts:4887](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4887) |
| <a id="compositediscontinuity"></a> `compositeDiscontinuity` | `boolean` \| `null` | De aanduiding die aangeeft of de discontinuïteit als een samenstel van discontinuïteiten beschreven is. Om praktische redenen kunnen discontinuïteiten tot een eenheid worden samengenomen, mits de onderlinge afstand kleiner is dan 20 cm. | [src/object-schema/generated/bhrgt.ts:4893](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4893) |
| <a id="spacing"></a> `spacing` | `number` \| `null` | De gemiddelde afstand tussen twee direct naast elkaar liggende discontinuïteiten in een samengestelde eenheid. In mm. | [src/object-schema/generated/bhrgt.ts:4899](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4899) |
| <a id="smooth"></a> `smooth` | `boolean` \| `null` | De aanduiding die aangeeft of het oppervlak van de discontinuïteit(en) al dan niet glad is. | [src/object-schema/generated/bhrgt.ts:4901](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4901) |
| <a id="apertureclass"></a> `apertureClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De kortste afstand tussen de twee vlakken die een discontinuïteit begrenzen die zich toont als een dun lichaam, uitgedrukt in een klasse. | [src/object-schema/generated/bhrgt.ts:4903](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4903) |
| <a id="infillmaterial"></a> `infillMaterial` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het materiaal waarmee de ruimte is opgevuld die een discontinuïteit die zich toont als een dun lichaam inneemt. | [src/object-schema/generated/bhrgt.ts:4905](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4905) |

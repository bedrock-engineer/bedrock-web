---
title: BoredInterval
prev: false
next: false
editUrl: false
---

# Interface: BoredInterval

Defined in: [src/object-schema/generated/bhrg.ts:8828](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8828)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="begindepth"></a> `beginDepth` | `number` \| `null` | De diepte waarop begonnen is met een bepaalde boortechniek een gat met een bepaalde diameter te maken. Normaliter is de begindiepte van het bovenste geboord interval gelijk aan 0. Wanneer materiaal is weggegraven en deze niet of summier is beschreven is de waarde groter dan 0. In m. | [src/object-schema/generated/bhrg.ts:8836](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8836) |
| <a id="enddepth"></a> `endDepth` | `number` \| `null` | De diepte waarop gestopt is met een bepaalde boortechniek een gat met een bepaalde diameter te maken. In m. | [src/object-schema/generated/bhrg.ts:8842](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8842) |
| <a id="boringtechnique"></a> `boringTechnique` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De techniek die gebruikt is om over een bepaald diepte-interval een gat met een bepaalde diameter in de ondergrond te maken. Bij de classificatie van boortechnieken wordt gekeken naar de manier waarop het gebruikte apparaat de grond in is gedreven. Code list `urn:bro:bhrg:BoringTechnique`. | [src/object-schema/generated/bhrg.ts:8850](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8850) |
| <a id="boreddiameter"></a> `boredDiameter` | `number` \| `null` | De diameter van het geboorde gat. Het gaat om de diameter van het gat dat door boren is ontstaan. Het uiteindelijk gat kan groter zijn doordat de wand afbrokkelt of gedeeltelijk instort. IMBRO/A Voor gegevens die zijn aangeleverd in het kader van archiefoverdracht kan de geboorde diameter niet bekend zijn. In mm. | [src/object-schema/generated/bhrg.ts:8858](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8858) |

---
title: NotDescribedInterval
prev: false
next: false
editUrl: false
---

# Interface: NotDescribedInterval

Defined in: [src/object-schema/generated/bhrg.ts:7376](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7376)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="begindepth"></a> `beginDepth` | `number` \| `null` | De diepte waarop het interval dat niet beschreven is begint. Wanneer het hele traject is bemonsterd om het dieptebereik volledig te beschrijven (continu bemonsterd is gelijk aan ja) is het boorprofiel beschreven als een opeenvolging van lagen en niet beschreven intervallen en die sluiten precies op elkaar aan. In m. | [src/object-schema/generated/bhrg.ts:7384](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7384) |
| <a id="enddepth"></a> `endDepth` | `number` \| `null` | De diepte waarop het interval dat niet beschreven is eindigt. In m. | [src/object-schema/generated/bhrg.ts:7390](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7390) |
| <a id="nodescriptionreason"></a> `noDescriptionReason` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De reden waarom het interval niet is beschreven. Een van de redenen waarom een interval niet is beschreven, is dat een beschrijving niet in standaardtermen te vatten is, omdat de samenhang van de lagen te zeer verstoord is door een post-sedimentaire discontinuïteit. In dat geval wordt aanbevolen een foto van het interval te maken en die in de registratie te doen opnemen. Code list `urn:bro:bhrg:NoDescriptionReason`. | [src/object-schema/generated/bhrg.ts:7398](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7398) |

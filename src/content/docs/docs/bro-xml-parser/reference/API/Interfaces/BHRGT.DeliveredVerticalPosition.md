---
title: DeliveredVerticalPosition
prev: false
next: false
editUrl: false
---

# Interface: DeliveredVerticalPosition

Defined in: [src/object-schema/generated/bhrgt.ts:5423](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5423)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="localverticalreferencepoint"></a> `localVerticalReferencePoint` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:bhrgt:LocalVerticalReferencePoint`. | [src/object-schema/generated/bhrgt.ts:5425](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5425) |
| <a id="offset"></a> `offset` | `number` \| `null` | In m. | [src/object-schema/generated/bhrgt.ts:5427](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5427) |
| <a id="waterdepth"></a> `waterDepth` | `number` \| `null` | In m. | [src/object-schema/generated/bhrgt.ts:5429](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5429) |
| <a id="verticaldatum"></a> `verticalDatum` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:bhrgt:VerticalDatum`. | [src/object-schema/generated/bhrgt.ts:5431](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5431) |
| <a id="verticalpositioningdate"></a> `verticalPositioningDate` | `string` \| [`VoidReason`](/docs/bro-xml-parser/reference/api/general/voidreason/)\<`"onbekend"`\> \| `null` | De datum waarop de verticale positie van het lokaal verticaal referentiepunt is bepaald. Het gegeven is van belang in verband met mogelijke veranderingen in de positie van het maaiveld of de waterbodem. In het geval de positie is bepaald op basis van het AHN geldt als datum 1 januari van het jaar waarin de gebruikte versie van het AHN voor het gebied waarin de locatie ligt, is vastgesteld. | [src/object-schema/generated/bhrgt.ts:5437](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5437) |
| <a id="verticalpositioningmethod"></a> `verticalPositioningMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:bhrgt:VerticalPositioningMethod`. | [src/object-schema/generated/bhrgt.ts:5439](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5439) |
| <a id="verticalpositioningoperator"></a> `verticalPositioningOperator` | [`Organization`](/docs/bro-xml-parser/reference/api/interfaces/bhrgtorganization/) \| `null` | - | [src/object-schema/generated/bhrgt.ts:5440](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L5440) |

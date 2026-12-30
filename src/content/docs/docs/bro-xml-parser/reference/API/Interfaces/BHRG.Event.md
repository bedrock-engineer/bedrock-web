---
title: Event
prev: false
next: false
editUrl: false
---

# Interface: Event

Defined in: [src/object-schema/generated/bhrg.ts:9006](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L9006)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="date"></a> `date` | `string` \| [`VoidReason`](/docs/bro-xml-parser/reference/api/general/voidreason/)\<`"onbekend"`\> | De datum waarop de gebeurtenis heeft plaatsgevonden. De basisregistratie ondergrond leidt bij het registreren de juiste waarde af uit de gegevens in het brondocument. De datum is gelijk aan de rapportagedatum van het deelonderzoek of de deelonderzoeken die worden overgedragen. | [src/object-schema/generated/bhrg.ts:9012](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L9012) |
| <a id="name"></a> `name` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De benaming van de gebeurtenis. Het gegeven staat niet in een brondocument, maar wordt automatisch door de basisregistratie ondergrond gegenereerd. Code list `urn:bro:bhrg:EventName`. | [src/object-schema/generated/bhrg.ts:9020](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L9020) |

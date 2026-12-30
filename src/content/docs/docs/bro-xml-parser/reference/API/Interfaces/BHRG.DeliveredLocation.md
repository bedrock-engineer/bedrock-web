---
title: DeliveredLocation
prev: false
next: false
editUrl: false
---

# Interface: DeliveredLocation

Defined in: [src/object-schema/generated/bhrg.ts:8980](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8980)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="location"></a> `location` | [`Location`](/docs/bro-xml-parser/reference/api/general/location/) | De coördinaten die zijn aangeleverd. | [src/object-schema/generated/bhrg.ts:8982](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8982) |
| <a id="horizontalpositioningdate"></a> `horizontalPositioningDate` | `string` \| [`VoidReason`](/docs/bro-xml-parser/reference/api/general/voidreason/)\<`"onbekend"`\> | De datum waarop de plaats van het booronderzoek op het aardoppervlak is bepaald. | [src/object-schema/generated/bhrg.ts:8984](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8984) |
| <a id="horizontalpositioningmethod"></a> `horizontalPositioningMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De werkwijze die is gevolgd voor de bepaling van de plaats van het booronderzoek op het aardoppervlak. Het gegeven geeft inzicht in de nauwkeurigheid waarmee de plaats van het booronderzoek op het aardoppervlak is bepaald. Code list `urn:bro:bhrg:HorizontalPositioningMethod`. | [src/object-schema/generated/bhrg.ts:8992](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8992) |
| <a id="horizontalpositioningoperator"></a> `horizontalPositioningOperator` | [`Organization`](/docs/bro-xml-parser/reference/api/interfaces/bhrgorganization/) \| `null` | Het KvK-nummer van de onderneming of de maatschappelijke activiteit van de rechtspersoon die voor de bronhouder geldt als verantwoordelijk voor de uitvoering van de plaatsbepaling, of het equivalent daarvan in een handelsregister van een andere lidstaat van de Europese Unie dan Nederland. Het gegeven wordt alleen uitgeleverd aan de dataleverancier en de bronhouder. | [src/object-schema/generated/bhrg.ts:8998](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8998) |

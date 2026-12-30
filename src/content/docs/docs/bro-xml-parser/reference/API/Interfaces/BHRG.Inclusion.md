---
title: Inclusion
prev: false
next: false
editUrl: false
---

# Interface: Inclusion

Defined in: [src/object-schema/generated/bhrg.ts:7957](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7957)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="soiltype"></a> `soilType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Het soort grond waaruit de eenheid bestaat, grof getypeerd. Code list `urn:bro:bhrg:SoilType`. | [src/object-schema/generated/bhrg.ts:7963](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7963) |
| <a id="percentageclass"></a> `percentageClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het procentuele aandeel in het volume van de grond, uitgedrukt in een klasse. IMBRO/A Het beschrijven van insluitsels maakt geen onderdeel uit van de beschrijfprocedure NEN 5104. Wanneer insluitsels zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 tot stand is gekomen (beschrijfkwaliteit geologischNEN5104Archief), is niet bekend hoe het aandeel is bepaald. In dat geval wordt de archiefklasse in plaats van de percentageklasse vastgelegd. | [src/object-schema/generated/bhrg.ts:7969](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7969) |
| <a id="archiveclass"></a> `archiveClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het aandeel in de grond, uitgedrukt in een klasse. IMBRO/A Dit gegeven komt alleen voor onder IMBRO/A, en alleen bij gegevens waarvan niet bekend is hoe het aandeel is uitgedrukt. Dat is het geval wanneer het beschrijven van het bestanddeel geen onderdeel uit maakt van de beschrijfprocedure of wanneer niet bekend is onder welke beschrijfprocedure de boormonsterbeschrijving tot stand is gekomen. Het beschrijven van insluitsels maakt geen onderdeel uit van de procedure NEN 5104. Wanneer insluitsels zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 tot stand is gekomen (beschrijfkwaliteit geologischNEN5104Archief), is niet bekend hoe het aandeel is bepaald. In dat geval wordt de archiefklasse in plaats van de percentageklasse vastgelegd. De hoeveelheid moet beschouwd worden als indicatief. | [src/object-schema/generated/bhrg.ts:7975](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7975) |
| <a id="colour"></a> `colour` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De kleur van het materiaal. | [src/object-schema/generated/bhrg.ts:7977](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7977) |
| <a id="geologicalorigin"></a> `geologicalOrigin` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De typering van de eenheid naar wording, voor zover dat voor een goed begrip relevant is. | [src/object-schema/generated/bhrg.ts:7979](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7979) |

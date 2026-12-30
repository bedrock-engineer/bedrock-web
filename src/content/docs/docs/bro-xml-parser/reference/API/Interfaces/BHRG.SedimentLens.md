---
title: SedimentLens
prev: false
next: false
editUrl: false
---

# Interface: SedimentLens

Defined in: [src/object-schema/generated/bhrg.ts:7932](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7932)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="soiltype"></a> `soilType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Het soort grond waaruit de eenheid bestaat. Code list `urn:bro:bhrg:SoilType`. | [src/object-schema/generated/bhrg.ts:7938](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7938) |
| <a id="percentageclass"></a> `percentageClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het procentuele aandeel in het volume van de grond, uitgedrukt in een klasse. IMBRO/A Het beschrijven van sedimentlenzen maakt geen onderdeel uit van de beschrijfprocedure NEN 5104. Wanneer sedimentlenzen zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 tot stand is gekomen (beschrijfkwaliteit geologischNEN5104Archief), is niet bekend hoe het aandeel is bepaald. In dat geval wordt de archiefklasse in plaats van de percentageklasse vastgelegd. | [src/object-schema/generated/bhrg.ts:7944](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7944) |
| <a id="archiveclass"></a> `archiveClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het aandeel in de grond, uitgedrukt in een klasse. IMBRO/A Dit gegeven komt alleen voor onder IMBRO/A, en alleen bij gegevens waarvan niet bekend is hoe het aandeel is uitgedrukt. Dat is het geval wanneer het beschrijven van het bestanddeel geen onderdeel uit maakt van de beschrijfprocedure of wanneer niet bekend is onder welke beschrijfprocedure de boormonsterbeschrijving tot stand is gekomen. Het beschrijven van sedimentlenzen maakt geen onderdeel uit van de procedure NEN 5104. Wanneer sedimentlenzen zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 tot stand is gekomen (beschrijfkwaliteit geologischNEN5104Archief), is niet bekend hoe het aandeel is bepaald. In dat geval wordt de archiefklasse in plaats van de percentageklasse vastgelegd. De hoeveelheid moet beschouwd worden als indicatief. | [src/object-schema/generated/bhrg.ts:7950](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7950) |
| <a id="colour"></a> `colour` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De kleur van het materiaal. | [src/object-schema/generated/bhrg.ts:7952](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7952) |
| <a id="geologicalorigin"></a> `geologicalOrigin` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De typering van de eenheid naar wording, voor zover dat voor een goed begrip relevant is. | [src/object-schema/generated/bhrg.ts:7954](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L7954) |

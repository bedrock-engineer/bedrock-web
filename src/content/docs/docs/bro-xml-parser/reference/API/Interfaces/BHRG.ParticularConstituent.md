---
title: ParticularConstituent
prev: false
next: false
editUrl: false
---

# Interface: ParticularConstituent

Defined in: [src/object-schema/generated/bhrg.ts:8461](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8461)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="constituenttype"></a> `constituentType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De naam van het bijzondere bestanddeel. Bij de standaard beschrijving wordt een kortere lijst gebruikt dan bij de uitgebreide beschrijving. Code list `urn:bro:bhrg:ParticularConstituentType`. | [src/object-schema/generated/bhrg.ts:8469](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8469) |
| <a id="percentageclass"></a> `percentageClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het procentuele aandeel in het volume van de grond, uitgedrukt in een klasse. IMBRO/A Wanneer bijzondere bestanddelen zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 tot stand is gekomen (beschrijfkwaliteit geologischNEN5104Archief) of bij een beschrijving die onder Berendsen en Stouthamer tot stand is gekomen (beschrijfkwaliteit fysischGeografischStandaardArchief), is niet bekend hoe het aandeel is bepaald. In dat geval wordt de archiefklasse in plaats van de percentageklasse vastgelegd. | [src/object-schema/generated/bhrg.ts:8475](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8475) |
| <a id="archiveclass"></a> `archiveClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het aandeel in het volume van de grond, uitgedrukt in een klasse. IMBRO/A Dit gegeven komt alleen voor onder IMBRO/A, en alleen bij gegevens waarvan niet bekend is hoe het aandeel is uitgedrukt. Wanneer bijzondere bestanddelen zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 of onder Berendsen en Stouthamer tot stand is gekomen (beschrijfkwaliteit geologischNEN5104Archief en fysischGeografischStandaardArchief), is niet bekend hoe het aandeel is bepaald. In dat geval wordt de archiefklasse in plaats van de percentageklasse vastgelegd. De hoeveelheid moet beschouwd worden als indicatief. | [src/object-schema/generated/bhrg.ts:8481](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8481) |

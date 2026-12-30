---
title: ArcheologicalConstituent
prev: false
next: false
editUrl: false
---

# Interface: ArcheologicalConstituent

Defined in: [src/object-schema/generated/bhrg.ts:8484](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8484)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="constituenttype"></a> `constituentType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Een categorie van bestanddelen die vanuit archeologisch oogpunt interessant is. Code list `urn:bro:bhrg:ArcheologicalConstituentType`. | [src/object-schema/generated/bhrg.ts:8490](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8490) |
| <a id="percentageclass"></a> `percentageClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het procentuele aandeel in het volume van de grond, uitgedrukt in een klasse. IMBRO/A Het beschrijven van archeologische bestanddelen maakt geen onderdeel uit van de beschrijfprocedures NEN 5104 (beschrijfkwaliteit geologischNEN5104Archief) en Berendsen en Stouthamer (beschrijfkwaliteit fysischGeografischStandaardArchief). Het gegeven kan eventueel als extra aspect zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 of Berendsen en Stouthamer tot stand is gekomen. In dat geval is niet bekend hoe (volgens welke procedure) het aandeel is bepaald en wordt de archiefklasse in plaats van de percentageklasse vastgelegd. | [src/object-schema/generated/bhrg.ts:8496](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8496) |
| <a id="archiveclass"></a> `archiveClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het aandeel in de grond, uitgedrukt in een klasse. IMBRO/A Dit gegeven komt alleen voor onder IMBRO/A, en alleen bij gegevens waarvan niet bekend is hoe het aandeel is uitgedrukt. Dat is het geval wanneer het beschrijven van het bestanddeel geen onderdeel uit maakt van de beschrijfprocedure of wanneer niet bekend is onder welke beschrijfprocedure de boormonsterbeschrijving tot stand is gekomen. Het beschrijven van archeologische bestanddelen maakt geen onderdeel uit van de beschrijfprocedures NEN 5104 (beschrijfkwaliteit geologischNEN5104Archief) en Berendsen en Stouthamer (beschrijfkwaliteit fysischGeografischStandaardArchief). Het gegeven kan eventueel als extra aspect zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 of Berendsen en Stouthamer tot stand is gekomen. In dat geval is niet bekend hoe (volgens welke procedure) het aandeel is bepaald en wordt de archiefklasse in plaats van de percentageklasse vastgelegd. De hoeveelheid moet beschouwd worden als indicatief. | [src/object-schema/generated/bhrg.ts:8502](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8502) |

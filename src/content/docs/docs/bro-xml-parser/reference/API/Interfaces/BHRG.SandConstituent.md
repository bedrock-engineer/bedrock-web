---
title: SandConstituent
prev: false
next: false
editUrl: false
---

# Interface: SandConstituent

Defined in: [src/object-schema/generated/bhrg.ts:8264](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8264)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="graincolour"></a> `grainColour` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De op basis van kleur onderscheiden categorie zandkorrels. Code list `urn:bro:bhrg:GrainColour`. | [src/object-schema/generated/bhrg.ts:8270](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8270) |
| <a id="percentageclass"></a> `percentageClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het procentuele aandeel in het volume van de zandfractie, uitgedrukt in een klasse. IMBRO/A Voor gegevens die zijn aangeleverd in het kader van archiefoverdracht is het aandeel in de praktijk meestal geschat in het volume van de grond. Het beschrijven van zandbestanddelen maakt geen onderdeel uit van de beschrijfprocedures NEN 5104 (beschrijfkwaliteit geologischNEN5104Archief) en Berendsen en Stouthamer (beschrijfkwaliteit fysischGeografischStandaardArchief). Het gegeven kan eventueel als extra aspect zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 of onder Berendsen en Stouthamer tot stand is gekomen. In dat geval is niet bekend hoe (volgens welke procedure) het aandeel is bepaald en wordt de archiefklasse in plaats van de percentageklasse vastgelegd. | [src/object-schema/generated/bhrg.ts:8276](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8276) |
| <a id="archiveclass"></a> `archiveClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het aandeel in de grond, uitgedrukt in een klasse. IMBRO/A Dit gegeven komt alleen voor onder IMBRO/A, en alleen bij gegevens waarvan niet bekend is hoe het aandeel is uitgedrukt. Dat is het geval wanneer het beschrijven van het bestanddeel geen onderdeel uit maakt van de beschrijfprocedure of wanneer niet bekend is onder welke beschrijfprocedure de boormonsterbeschrijving tot stand is gekomen. Het beschrijven van zandbestanddelen maakt geen onderdeel uit van de beschrijfprocedures NEN 5104 (beschrijfkwaliteit geologischNEN5104Archief) en Berendsen en Stouthamer (beschrijfkwaliteit fysischGeografischStandaardArchief). Het gegeven kan eventueel als extra aspect zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 of Berendsen en Stouthamer tot stand is gekomen. In dat geval is niet bekend hoe (volgens welke procedure) het aandeel is bepaald en wordt de archiefklasse in plaats van de percentageklasse vastgelegd. De hoeveelheid moet beschouwd worden als indicatief. | [src/object-schema/generated/bhrg.ts:8282](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8282) |

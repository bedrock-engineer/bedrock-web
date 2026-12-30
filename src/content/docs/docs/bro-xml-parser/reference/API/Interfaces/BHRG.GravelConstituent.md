---
title: GravelConstituent
prev: false
next: false
editUrl: false
---

# Interface: GravelConstituent

Defined in: [src/object-schema/generated/bhrg.ts:8352](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8352)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="graveltype"></a> `gravelType` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De op basis van gesteente of mineraal onderscheiden categorie grindkorrels. De samenstelling van de grindfractie wordt bij uitgebreide beschrijvingen in detail beschreven. Bij standaardbeschrijvingen wordt gewoonlijk een kortere lijst gebruikt en worden bepaalde categorieën niet onderverdeeld. Het staat de uitvoerder echter vrij bij standaardbeschrijvingen dezelfde lijst te gebruiken als bij uitgebreide beschrijvingen. Code list `urn:bro:bhrg:GravelType`. | [src/object-schema/generated/bhrg.ts:8360](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8360) |
| <a id="fractionproportion"></a> `fractionProportion` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het aandeel in de massa van de fractie, uitgedrukt in een percentageklasse. IMBRO/A Het beschrijven van grindbestanddelen maakt geen onderdeel uit van de beschrijfprocedures NEN 5104 en Berendsen en Stouthamer. Het gegeven kan eventueel als extra aspect zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 (beschrijfkwaliteit geologischNEN5104Archief) of Berendsen en Stouthamer (beschrijfkwaliteit fysischGeografischStandaardArchief) tot stand is gekomen. In dat geval is niet bekend hoe (volgens welke procedure) het aandeel is bepaald en wordt de fractieaandeel archief in plaats van de fractieaandeel vastgelegd. | [src/object-schema/generated/bhrg.ts:8366](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8366) |
| <a id="archiveclass"></a> `archiveClass` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | Het aandeel in de grond, uitgedrukt in een klasse. IMBRO/A Dit gegeven komt alleen voor onder IMBRO/A, en alleen bij gegevens waarvan niet bekend is hoe het aandeel is uitgedrukt. Dat is het geval wanneer het beschrijven van het bestanddeel geen onderdeel uit maakt van de beschrijfprocedure of wanneer niet bekend is onder welke beschrijfprocedure de boormonsterbeschrijving tot stand is gekomen. Het beschrijven van grindbestanddelen maakt geen onderdeel uit van de beschrijfprocedures NEN 5104 (beschrijfkwaliteit geologischNEN5104Archief) en Berendsen en Stouthamer (beschrijfkwaliteit fysischGeografischStandaardArchief). Het gegeven kan eventueel als extra aspect zijn vastgelegd bij een boormonsterbeschrijving die onder NEN 5104 (beschrijfkwaliteit geologischNEN5104Archief) of Berendsen en Stouthamer (beschrijfkwaliteit fysischGeografischStandaardArchief) tot stand is gekomen. In dat geval is niet bekend hoe (volgens welke procedure) het aandeel is bepaald en wordt de fractieaandeel archief in plaats van de fractieaandeel vastgelegd. De hoeveelheid moet beschouwd worden als indicatief. | [src/object-schema/generated/bhrg.ts:8372](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L8372) |

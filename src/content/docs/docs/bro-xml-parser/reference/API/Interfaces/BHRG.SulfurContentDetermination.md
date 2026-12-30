---
title: SulfurContentDetermination
prev: false
next: false
editUrl: false
---

# Interface: SulfurContentDetermination

Defined in: [src/object-schema/generated/bhrg.ts:6321](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L6321)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="determinationprocedure"></a> `determinationProcedure` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De procedure die aangeeft onder welke afspraken de bepaling is uitgevoerd. Code list `urn:bro:bhrg:DeterminationProcedure`. | [src/object-schema/generated/bhrg.ts:6327](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L6327) |
| <a id="determinationmethod"></a> `determinationMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De manier waarop het zwavelgehalte is bepaald. Code list `urn:bro:bhrg:DeterminationMethod`. | [src/object-schema/generated/bhrg.ts:6333](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L6333) |
| <a id="performanceirregularity"></a> `performanceIrregularity` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/)[] | Een bijzonderheid die zich tijdens de uitvoering van de bepaling heeft voorgedaan en die van invloed kan zijn op de resultaten. Tijdens de uitvoering kunnen zich kleine problemen voordoen waardoor de uitvoerder de bepaling niet helemaal op de ideale wijze kan uitvoeren. Het kan voorkomen dat de massa van het proefstuk kleiner is dan de procedure voorschrijft of het kan voorkomen dat de bepaling is uitgevoerd op het materiaal waarvan eerst de hydrofysische eigenschappen zijn bepaald. Wanneer een dergelijke situatie zich voordoet en het probleem van invloed kan zijn op het resultaat, legt de uitvoerder het als bijzonderheid vast. | [src/object-schema/generated/bhrg.ts:6339](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L6339) |
| <a id="materialirregularity"></a> `materialIrregularity` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/)[] | Een bijzonderheid die bij de bepaling is geconstateerd door het onderzochte materiaal te bekijken, en die van invloed kan zijn op de resultaten van de bepaling. Tijdens de uitvoering kunnen er bijzonderheden worden geconstateerd die extra informatie over de aard van het onderzochte materiaal geven. Het materiaal kan door droging desintegreren of van kleur veranderen. In de huidige praktijk legt de uitvoerder eventuele bijzonderheden altijd vast. | [src/object-schema/generated/bhrg.ts:6345](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L6345) |
| <a id="detectionlimit"></a> `detectionLimit` | `number` | De laagste waarde waarbij het zwavelgehalte bepaald kan worden. De detectielimiet wordt door de uitvoerder vastgesteld na uitvoering van de bepaling. Hoe dichter de waarde van het zwavelgehalte bij de detectielimiet is hoe groter de meetonnauwkeurigheid. Het komt sporadisch voor dat het organisch koolstofgehalte onder de detectielimiet zit. In %. | [src/object-schema/generated/bhrg.ts:6353](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L6353) |
| <a id="sulfurcontent"></a> `sulfurContent` | `number` | Het aandeel zwavel in de massa van het droge materiaal. In %. | [src/object-schema/generated/bhrg.ts:6359](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L6359) |

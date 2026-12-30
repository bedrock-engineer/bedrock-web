---
title: VolumetricMassDensityDetermination
prev: false
next: false
editUrl: false
---

# Interface: VolumetricMassDensityDetermination

Defined in: [src/object-schema/generated/bhrgt.ts:4246](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4246)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="determinationprocedure"></a> `determinationProcedure` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De procedure die aangeeft onder welke afspraken de bepaling is uitgevoerd. Code list `urn:bro:bhrgt:DeterminationProcedure`. | [src/object-schema/generated/bhrgt.ts:4252](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4252) |
| <a id="determinationmethod"></a> `determinationMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De manier waarop de volumieke massa is bepaald. De volumieke massa wordt berekend uit metingen van het volume en de massa. De metingen vallen altijd onder de lineaire meetmethode in de ISO 17892-2. Afhankelijk van de methode is de bepaling meer of minder nauwkeurig. De nauwkeurige methoden worden uitgevoerd in het laboratorium. De minder nauwkeurige methode wordt normaliter in het veld uitgevoerd en dat is bepaling waarbij het materiaal tijdens de bepaling nog in de monstercontainer zit. Wanneer de verantwoordelijkheid voor het aanleveren van het resultaat van een veldbepaling niet duidelijk is geregeld, kan het in de boormonsteranalyse ontbreken. Code list `urn:bro:bhrgt:DeterminationMethod`. | [src/object-schema/generated/bhrgt.ts:4260](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4260) |
| <a id="samplemoistness"></a> `sampleMoistness` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De vochtigheidstoestand van het materiaal op het moment van bepalen. Volledig uitgedroogd materiaal wordt niet in behandeling genomen omdat de kans groot is dat door de verdamping van water het volume van het monster is gewijzigd. Code list `urn:bro:bhrgt:SampleMoistness`. | [src/object-schema/generated/bhrgt.ts:4268](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4268) |
| <a id="performanceirregularity"></a> `performanceIrregularity` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/)[] | Een bijzonderheid die zich tijdens de uitvoering van de bepaling heeft voorgedaan en die van invloed kan zijn op de resultaten. Tijdens de uitvoering kunnen zich kleine problemen voordoen waardoor de uitvoerder de bepaling niet helemaal op de ideale wijze kan uitvoeren. Wanneer een dergelijke situatie zich voordoet en het probleem van invloed kan zijn op het resultaat, legt de uitvoerder het als bijzonderheid vast. | [src/object-schema/generated/bhrgt.ts:4274](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4274) |
| <a id="volumetricmassdensity"></a> `volumetricMassDensity` | `number` | De massa van het materiaal per eenheid van volume. De volumieke massa van het geheel aan materialen en dat zijn de vaste delen, lucht en het poriënwater. In g/cm3. | [src/object-schema/generated/bhrgt.ts:4282](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4282) |

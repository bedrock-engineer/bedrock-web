---
title: WaterContentDetermination
prev: false
next: false
editUrl: false
---

# Interface: WaterContentDetermination

Defined in: [src/object-schema/generated/bhrgt.ts:4308](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4308)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="determinationprocedure"></a> `determinationProcedure` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De procedure die aangeeft onder welke afspraken de bepaling is uitgevoerd. Code list `urn:bro:bhrgt:DeterminationProcedure`. | [src/object-schema/generated/bhrgt.ts:4314](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4314) |
| <a id="determinationmethod"></a> `determinationMethod` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De manier waarop het watergehalte is bepaald. Het materiaal wordt in de huidige praktijk altijd in de oven gedroogd. In het uitzonderlijke geval dat het type analyse een niet verstoord monster vereist en het proefstuk praktisch de volledige doorsnede van een boormonster omvat en de hoeveelheid water in het proefstuk tijdens de analyse verandert, kan het watergehalte niet zonder meer worden bepaald. In dat geval wordt het materiaal na afloop gedroogd in de oven en wordt het watergehalte berekend uit het massaverlies dat het gevolg is van de verdamping van het water en de hoeveelheid uitgeperst water. Code list `urn:bro:bhrgt:DeterminationMethod`. | [src/object-schema/generated/bhrgt.ts:4322](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4322) |
| <a id="samplemoistness"></a> `sampleMoistness` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) \| `null` | De vochtigheidstoestand van het materiaal op het moment van bepalen. Volledig uitgedroogd materiaal wordt niet gebruikt voor de bepaling. | [src/object-schema/generated/bhrgt.ts:4328](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4328) |
| <a id="removedmaterial"></a> `removedMaterial` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/)[] | De aanduiding die aangeeft welke bestanddelen voorafgaand aan de bepaling uit het te onderzoeken materiaal zijn verwijderd. De afspraak is dat botresten, ijzerconcreties en niet-stenig antropogeen materiaal voorafgaand aan de bepaling worden verwijderd. Afhankelijk van de opdracht kunnen ook andere bestanddelen vooraf worden verwijderd. Die bestanddelen worden gespecificeerd. Verwijdering gebeurt handmatig en enkel grove bestanddelen worden verwijderd. De afspraak wordt opgenomen in de Nationale Praktijkrichtlijn. | [src/object-schema/generated/bhrgt.ts:4334](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4334) |
| <a id="determinationresult"></a> `determinationResult` | [`DeterminationResult`](/docs/bro-xml-parser/reference/api/interfaces/bhrgtdeterminationresult/)[] | Het watergehalte van het materiaal. | [src/object-schema/generated/bhrgt.ts:4336](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4336) |
| <a id="performanceirregularity"></a> `performanceIrregularity` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/)[] | - | [src/object-schema/generated/bhrgt.ts:4337](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrgt.ts#L4337) |

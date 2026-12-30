---
title: BoreholeSampleAnalysis
prev: false
next: false
editUrl: false
---

# Interface: BoreholeSampleAnalysis

Defined in: [src/object-schema/generated/bhrg.ts:5766](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L5766)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="analysisreportdate"></a> `analysisReportDate` | `string` | De datum waarop de uitvoerder van de analyse alle gegevens van de boormonsteranalyse aan de bronhouder heeft overgedragen. IMBRO/A Historische gegevens van de boormonsteranalyse vallen buiten het bereik van deze versie van de catalogus. | [src/object-schema/generated/bhrg.ts:5772](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L5772) |
| <a id="analysisprocedure"></a> `analysisProcedure` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | De richtlijn die aangeeft onder welke algemene afspraken de boormonsteranalyse is uitgevoerd. In de praktijkrichtlijn zijn (worden) afspraken opgenomen die aangeven hoe monsters behandeld worden en algemene afspraken die aanvullend zijn op de internationale bepalingsprocedures. De praktijkrichtlijn van de Geologische Dienst Nederland is er nog niet en is naar verwachting gereed in 2023. Code list `urn:bro:bhrg:AnalysisProcedure`. | [src/object-schema/generated/bhrg.ts:5780](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L5780) |
| <a id="analysisoperator"></a> `analysisOperator` | [`Organization`](/docs/bro-xml-parser/reference/api/interfaces/bhrgorganization/) \| `null` | Het KvK-nummer van de onderneming of de maatschappelijke activiteit van de rechtspersoon die voor de bronhouder geldt als verantwoordelijk voor de uitvoering van de boormonsteranalyse, of het equivalent daarvan in een handelsregister van een andere lidstaat van de Europese Unie dan Nederland. Het gegeven wordt alleen uitgeleverd aan de dataleverancier en de bronhouder. | [src/object-schema/generated/bhrg.ts:5786](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L5786) |
| <a id="investigatedinterval"></a> `investigatedInterval` | [`InvestigatedInterval`](/docs/bro-xml-parser/reference/api/interfaces/bhrginvestigatedinterval/)[] | - | [src/object-schema/generated/bhrg.ts:5787](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/bhrg.ts#L5787) |

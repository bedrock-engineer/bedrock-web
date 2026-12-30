---
title: CPTObject
prev: false
next: false
editUrl: false
---

# Interface: CPTObject

Defined in: [src/object-schema/generated/cpt.ts:1280](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1280)

A CPT entry, as a BRO-XML file holds it.

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="registrationobject"></a> `registrationObject` | `"CPT_O"` \| `"CPT_O_DP"` | The name of the element in the BRO-XML file that held the BRO entry. | [src/object-schema/generated/cpt.ts:1282](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1282) |
| <a id="broid"></a> `broId` | `string` | - | [src/object-schema/generated/cpt.ts:1283](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1283) |
| <a id="deliveryaccountableparty"></a> `deliveryAccountableParty` | `string` \| `null` | - | [src/object-schema/generated/cpt.ts:1284](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1284) |
| <a id="objectidaccountableparty"></a> `objectIdAccountableParty` | `string` \| `null` | - | [src/object-schema/generated/cpt.ts:1285](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1285) |
| <a id="deliveryresponsibleparty"></a> `deliveryResponsibleParty` | `string` \| `null` | - | [src/object-schema/generated/cpt.ts:1286](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1286) |
| <a id="qualityregime"></a> `qualityRegime` | `string` | - | [src/object-schema/generated/cpt.ts:1287](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1287) |
| <a id="deliverycontext"></a> `deliveryContext` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:cpt:DeliveryContext`. | [src/object-schema/generated/cpt.ts:1289](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1289) |
| <a id="surveypurpose"></a> `surveyPurpose` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:cpt:SurveyPurpose`. | [src/object-schema/generated/cpt.ts:1291](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1291) |
| <a id="researchreportdate"></a> `researchReportDate` | `string` \| [`VoidReason`](/docs/bro-xml-parser/reference/api/general/voidreason/)\<`"onbekend"`\> | - | [src/object-schema/generated/cpt.ts:1292](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1292) |
| <a id="cptstandard"></a> `cptStandard` | [`Coded`](/docs/bro-xml-parser/reference/api/general/coded/) | Code list `urn:bro:cpt:CPTStandard`. | [src/object-schema/generated/cpt.ts:1294](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1294) |
| <a id="additionalinvestigationperformed"></a> `additionalInvestigationPerformed` | `string` | - | [src/object-schema/generated/cpt.ts:1295](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1295) |
| <a id="standardizedlocation"></a> `standardizedLocation` | [`StandardizedLocation`](/docs/bro-xml-parser/reference/api/interfaces/cptstandardizedlocation/) | - | [src/object-schema/generated/cpt.ts:1296](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1296) |
| <a id="researchoperator"></a> `researchOperator` | `string` \| `null` | - | [src/object-schema/generated/cpt.ts:1297](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1297) |
| <a id="deliveredlocation"></a> `deliveredLocation` | [`DeliveredLocation`](/docs/bro-xml-parser/reference/api/interfaces/cptdeliveredlocation/) | - | [src/object-schema/generated/cpt.ts:1298](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1298) |
| <a id="deliveredverticalposition"></a> `deliveredVerticalPosition` | [`DeliveredVerticalPosition`](/docs/bro-xml-parser/reference/api/interfaces/cptdeliveredverticalposition/) | - | [src/object-schema/generated/cpt.ts:1299](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1299) |
| <a id="additionalinvestigation"></a> `additionalInvestigation` | \| [`AdditionalInvestigation`](/docs/bro-xml-parser/reference/api/interfaces/cptadditionalinvestigation/) \| `null` | - | [src/object-schema/generated/cpt.ts:1300](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1300) |
| <a id="conepenetrometersurvey"></a> `conePenetrometerSurvey` | [`ConePenetrometerSurvey`](/docs/bro-xml-parser/reference/api/interfaces/cptconepenetrometersurvey/) | - | [src/object-schema/generated/cpt.ts:1301](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1301) |
| <a id="registrationhistory"></a> `registrationHistory` | [`RegistrationHistory`](/docs/bro-xml-parser/reference/api/interfaces/cptregistrationhistory/) | - | [src/object-schema/generated/cpt.ts:1302](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/cpt.ts#L1302) |

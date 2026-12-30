---
title: GLDObject
prev: false
next: false
editUrl: false
---

# Interface: GLDObject

Defined in: [src/object-schema/generated/gld.ts:481](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L481)

A GLD entry, as a BRO-XML file holds it.

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="registrationobject"></a> `registrationObject` | `"GLD_O"` \| `"GLD_O_DP"` | The name of the element in the BRO-XML file that held the BRO entry. | [src/object-schema/generated/gld.ts:483](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L483) |
| <a id="broid"></a> `broId` | `string` | - | [src/object-schema/generated/gld.ts:484](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L484) |
| <a id="deliveryaccountableparty"></a> `deliveryAccountableParty` | `string` \| `null` | - | [src/object-schema/generated/gld.ts:485](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L485) |
| <a id="objectidaccountableparty"></a> `objectIdAccountableParty` | `string` \| `null` | - | [src/object-schema/generated/gld.ts:486](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L486) |
| <a id="deliveryresponsibleparty"></a> `deliveryResponsibleParty` | `string` \| `null` | - | [src/object-schema/generated/gld.ts:487](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L487) |
| <a id="qualityregime"></a> `qualityRegime` | `string` | - | [src/object-schema/generated/gld.ts:488](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L488) |
| <a id="registrationhistory"></a> `registrationHistory` | [`RegistrationHistory`](/docs/bro-xml-parser/reference/api/interfaces/gldregistrationhistory/) | De gegevens die de geschiedenis van het object in de registratie ondergrond markeren. De gegevens staan niet in een brondocument, maar worden automatisch door de basisregistratie ondergrond gegenereerd. | [src/object-schema/generated/gld.ts:494](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L494) |
| <a id="researchfirstdate"></a> `researchFirstDate` | `string` \| `null` | De datum waarop de eerste meting van het grondwaterstandonderzoek is uitgevoerd. Het gegeven staat niet in een brondocument, maar wordt automatisch door de basisregistratie ondergrond afgeleid van de begindatum van de observatieperiode van de entiteit Observatie behorende bij de observatie met de oudste begindatum. | [src/object-schema/generated/gld.ts:500](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L500) |
| <a id="researchlastdate"></a> `researchLastDate` | `string` \| `null` | De datum van de recentste meting die beschikbaar is van het grondwaterstandonderzoek. Het gegeven staat niet in een brondocument, maar wordt automatisch door de basisregistratie ondergrond afgeleid van de einddatum van de observatieperiode van de entiteit Observatie behorende bij de observatie met de meest recente einddatum. | [src/object-schema/generated/gld.ts:506](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L506) |
| <a id="groundwatermonitoringnet"></a> `groundwaterMonitoringNet` | [`GroundwaterMonitoringNet`](/docs/bro-xml-parser/reference/api/interfaces/gldgroundwatermonitoringnet/)[] | - | [src/object-schema/generated/gld.ts:507](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L507) |
| <a id="monitoringpoint"></a> `monitoringPoint` | [`GroundwaterMonitoringTube`](/docs/bro-xml-parser/reference/api/interfaces/gldgroundwatermonitoringtube/) | - | [src/object-schema/generated/gld.ts:508](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L508) |
| <a id="observation"></a> `observation` | [`OM_Observation`](/docs/bro-xml-parser/reference/api/interfaces/gldom_observation/)[] | - | [src/object-schema/generated/gld.ts:509](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L509) |

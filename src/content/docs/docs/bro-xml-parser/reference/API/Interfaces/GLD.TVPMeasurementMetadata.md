---
title: TVPMeasurementMetadata
prev: false
next: false
editUrl: false
---

# Interface: TVPMeasurementMetadata

Defined in: [src/object-schema/generated/gld.ts:540](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L540)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="qualifier"></a> `qualifier` | [`Category`](/docs/bro-xml-parser/reference/api/interfaces/gldcategory/)[] | A general qualifier for the point to define influencing conditions, or other qualifying information. A broader, more flexible location for qualifiers. | [src/object-schema/generated/gld.ts:542](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L542) |
| <a id="interpolationtype"></a> `interpolationType` | `string` \| `null` | The interpolation type of the time series point. This describes the nature of the value to the time with which it is associated. E.g. average in the preceeding interval. The URL codes are available at http://www.opengis.net/def/waterml/2.0/interpolationType/ | [src/object-schema/generated/gld.ts:544](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L544) |
| <a id="censoredreason"></a> `censoredReason` | `string` \| `null` | Specifies the reason the value has been censored. e.g. left/right censoring, | [src/object-schema/generated/gld.ts:546](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L546) |

---
title: ObservationMetadata
prev: false
next: false
editUrl: false
---

# Interface: ObservationMetadata

Defined in: [src/object-schema/generated/gld.ts:593](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L593)

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="contact"></a> `contact` | [`CI_ResponsibleParty`](/docs/bro-xml-parser/reference/api/interfaces/gldci_responsibleparty/)[] | - | [src/object-schema/generated/gld.ts:594](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L594) |
| <a id="datestamp"></a> `dateStamp` | [`Date_Property`](/docs/bro-xml-parser/reference/api/interfaces/glddate_property/) | - | [src/object-schema/generated/gld.ts:595](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L595) |
| <a id="status"></a> `status` | `string` \| `null` | Indicates the statues of the observation. E.g. unreleased, verified etc. | [src/object-schema/generated/gld.ts:597](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L597) |
| <a id="parameter"></a> `parameter` | [`NamedValue`](/docs/bro-xml-parser/reference/api/interfaces/gldnamedvalue/)[] | A soft-typed parameter to allow extension through name-value pairs. | [src/object-schema/generated/gld.ts:599](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/generated/gld.ts#L599) |

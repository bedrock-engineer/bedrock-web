---
title: ObjectSchema
prev: false
next: false
editUrl: false
---

# Interface: ObjectSchema\<K, T\>

Defined in: [src/object-schema/schema.ts:13](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/schema.ts#L13)

The object schema of BRO type `K`, which reads entries of type `T`.

## Type Parameters

| Type Parameter | Default type |
| ------ | ------ |
| `K` *extends* [`BROType`](/docs/bro-xml-parser/reference/api/general/brotype/) | [`BROType`](/docs/bro-xml-parser/reference/api/general/brotype/) |
| `T` | `unknown` |

## Properties

| Property | Modifier | Type | Description | Defined in |
| ------ | ------ | ------ | ------ | ------ |
| <a id="brotype"></a> `broType` | `readonly` | `K` | The BRO type it reads. | [src/object-schema/schema.ts:15](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/schema.ts#L15) |
| <a id="namespace"></a> `namespace` | `readonly` | `string` | The namespace of the dispatch documents it reads, such as `http://www.broservices.nl/xsd/dscpt/1.1`. | [src/object-schema/schema.ts:17](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/schema.ts#L17) |
| <a id="release"></a> `release` | `readonly` | `string` | The release of BRO's XSD it was generated from, such as `1.1.1`. | [src/object-schema/schema.ts:19](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/schema.ts#L19) |
| <a id="node"></a> `node` | `readonly` | `SchemaNode` | The object schema itself. | [src/object-schema/schema.ts:21](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/schema.ts#L21) |
| <a id="object"></a> `[OBJECT]?` | `readonly` | `T` | The type of what it reads; only for TypeScript. | [src/object-schema/schema.ts:23](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/schema.ts#L23) |

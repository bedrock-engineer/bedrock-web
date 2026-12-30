---
title: ParseMeta
prev: false
next: false
editUrl: false
---

# Interface: ParseMeta

Defined in: [src/types/index.ts:14](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L14)

About the parsed document: its schema version, and what was warned about.

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="schemaversion"></a> `schemaVersion` | `string` | The version in the document's namespace, such as `1.1`, or a bare major such as `3`. | [src/types/index.ts:16](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L16) |
| <a id="schemanamespace"></a> `schemaNamespace` | `string` | The namespace of the document. | [src/types/index.ts:19](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L19) |
| <a id="warnings"></a> `warnings` | `string`[] | What the reader warns about, each with where in the document it is: a value it could not read (which is then `null`), an element or text the schema does not read, and a document of another minor version than the schema's. | [src/types/index.ts:26](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L26) |

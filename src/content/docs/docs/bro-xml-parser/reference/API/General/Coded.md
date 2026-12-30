---
title: Coded
prev: false
next: false
editUrl: false
---

# Interface: Coded

Defined in: [src/object-schema/values.ts:21](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/values.ts#L21)

A BRO coded value: the `code` text plus the `codeSpace` domain URI that the XML
carries as a `codeSpace` attribute (e.g. `urn:bro:cpt:QualityClass`).

First-class data, so the domain is never guessed from a field name — the
`describe` helper in the `/reference-codes` subpath resolves it correctly by
`codeSpace`.

## Properties

| Property | Type | Defined in |
| ------ | ------ | ------ |
| <a id="code"></a> `code` | `string` | [src/object-schema/values.ts:22](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/values.ts#L22) |
| <a id="codespace"></a> `codeSpace` | `string` | [src/object-schema/values.ts:23](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/values.ts#L23) |

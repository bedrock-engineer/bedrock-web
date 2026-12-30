---
title: SelectOptions
prev: false
next: false
editUrl: false
---

# Interface: SelectOptions\<T, M\>

Defined in: [src/object-schema/entry.ts:18](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/entry.ts#L18)

Options of a `parse*` method.

## Type Parameters

| Type Parameter |
| ------ |
| `T` |
| `M` |

## Properties

| Property | Type | Description | Defined in |
| ------ | ------ | ------ | ------ |
| <a id="select"></a> `select` | `M` & `Exact`\<`T`, `M`\> | Read only the fields this mask selects, in the shape of the type: `true` takes a field whole, an object some of its fields (of each item, for an array). | [src/object-schema/entry.ts:23](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/entry.ts#L23) |

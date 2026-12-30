---
title: SelectedData
prev: false
next: false
editUrl: false
---

# Type Alias: SelectedData\<K, T, M\>

```ts
type SelectedData<K, T, M> = Selected<T, M> & object;
```

Defined in: [src/object-schema/entry.ts:27](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/entry.ts#L27)

What a `parse*` method returns for a selection: the selected fields, plus `broType` and `meta`.

## Type Declaration

| Name | Type | Defined in |
| ------ | ------ | ------ |
| `broType` | `K` | [src/object-schema/entry.ts:28](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/entry.ts#L28) |
| `meta` | [`ParseMeta`](/docs/bro-xml-parser/reference/api/general/parsemeta/) | [src/object-schema/entry.ts:29](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/entry.ts#L29) |

## Type Parameters

| Type Parameter |
| ------ |
| `K` *extends* [`BROType`](/docs/bro-xml-parser/reference/api/general/brotype/) |
| `T` |
| `M` |

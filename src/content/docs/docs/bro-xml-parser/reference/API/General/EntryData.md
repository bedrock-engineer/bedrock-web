---
title: EntryData
prev: false
next: false
editUrl: false
---

# Type Alias: EntryData\<K, T\>

```ts
type EntryData<K, T> = object & T;
```

Defined in: [src/types/index.ts:51](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L51)

A parsed BRO entry of type `K`: the object its schema reads (`T`), plus
`broType` and `meta` (parse metadata).

## Type Declaration

| Name | Type | Defined in |
| ------ | ------ | ------ |
| `broType` | `K` | [src/types/index.ts:51](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L51) |
| `meta` | [`ParseMeta`](/docs/bro-xml-parser/reference/api/general/parsemeta/) | [src/types/index.ts:51](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L51) |

## Type Parameters

| Type Parameter |
| ------ |
| `K` *extends* [`BROType`](/docs/bro-xml-parser/reference/api/general/brotype/) |
| `T` |

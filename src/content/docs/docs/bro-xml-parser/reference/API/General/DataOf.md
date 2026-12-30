---
title: DataOf
prev: false
next: false
editUrl: false
---

# Type Alias: DataOf\<S\>

```ts
type DataOf<S> = S extends ObjectSchema<infer K, infer T> ? EntryData<K, T> : never;
```

Defined in: [src/object-schema/entry.ts:33](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/entry.ts#L33)

The parsed entry of the BRO type that schema `S` reads.

## Type Parameters

| Type Parameter |
| ------ |
| `S` |

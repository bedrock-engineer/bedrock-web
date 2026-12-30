---
title: SelectedOf
prev: false
next: false
editUrl: false
---

# Type Alias: SelectedOf\<S, M\>

```ts
type SelectedOf<S, M> = S extends ObjectSchema<infer K, infer T> ? SelectedData<K, T, M> : never;
```

Defined in: [src/object-schema/entry.ts:36](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/entry.ts#L36)

The parsed selection of the BRO type that schema `S` reads.

## Type Parameters

| Type Parameter |
| ------ |
| `S` |
| `M` |

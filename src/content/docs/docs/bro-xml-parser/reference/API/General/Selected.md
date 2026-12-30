---
title: Selected
prev: false
next: false
editUrl: false
---

# Type Alias: Selected\<T, M\>

```ts
type Selected<T, M> = M extends true ? T : null extends T ? Selected<NonNullable<T>, M> | null : T extends ReadonlyArray<infer I> ? Selected<I, M>[] : { [K in keyof T as K extends keyof M ? K : never]: Selected<T[K], M[K & keyof M]> };
```

Defined in: [src/object-schema/select.ts:29](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/select.ts#L29)

The part of `T` that mask `M` selects: the selected fields, with their docs, in the order of `T`.

## Type Parameters

| Type Parameter |
| ------ |
| `T` |
| `M` |

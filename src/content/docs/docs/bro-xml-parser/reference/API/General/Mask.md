---
title: Mask
prev: false
next: false
editUrl: false
---

# Type Alias: Mask\<T\>

```ts
type Mask<T> = [Inner<T>] extends [Whole] ? true : true | { [K in keyof Inner<T>]?: Mask<Inner<T>[K]> };
```

Defined in: [src/object-schema/select.ts:16](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/select.ts#L16)

A mask for a field of type `T`: `true`, or, for an object, a mask for some of its fields.

## Type Parameters

| Type Parameter |
| ------ |
| `T` |

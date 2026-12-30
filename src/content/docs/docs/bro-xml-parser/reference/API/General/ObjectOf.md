---
title: ObjectOf
prev: false
next: false
editUrl: false
---

# Type Alias: ObjectOf\<S\>

```ts
type ObjectOf<S> = S extends ObjectSchema<BROType, infer T> ? T : never;
```

Defined in: [src/object-schema/schema.ts:27](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/object-schema/schema.ts#L27)

The type of what an object schema reads.

## Type Parameters

| Type Parameter |
| ------ |
| `S` |

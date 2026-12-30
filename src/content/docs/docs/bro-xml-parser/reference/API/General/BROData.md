---
title: BROData
prev: false
next: false
editUrl: false
---

# Type Alias: BROData

```ts
type BROData = DataByType[BROType];
```

Defined in: [src/types/index.ts:106](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L106)

Union type for all BRO data types.

Discriminated on the top-level `broType` field:
```typescript
const data = parse(xmlText);
if (data.broType === 'CPT') {
  // data is narrowed to CPTData
}
```

---
title: ParseMethod
prev: false
next: false
editUrl: false
---

# Interface: ParseMethod()\<S\>

Defined in: [src/parser.ts:59](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/parser.ts#L59)

A parse function of one BRO type: the whole entry, or with `select` only the
fields it names. It throws a [BROParseError](/docs/bro-xml-parser/reference/api/general/broparseerror/) for a document without a
namespace (`MISSING_NAMESPACE`), of another BRO type (`WRONG_BRO_TYPE`), of
another major version (`INCOMPATIBLE_VERSION`), or without a value its schema
requires (`MISSING_REQUIRED_FIELD`).

## Example

```typescript
const cpt = parseCPT(xmlString, {
  select: { broId: true, conePenetrometerSurvey: { trajectory: { finalDepth: true } } },
});
cpt.conePenetrometerSurvey.trajectory.finalDepth; // number
```

## Type Parameters

| Type Parameter |
| ------ |
| `S` *extends* [`ObjectSchema`](/docs/bro-xml-parser/reference/api/general/objectschema/) |

## Call Signature

```ts
ParseMethod(xmlText): DataOf<S>;
```

Defined in: [src/parser.ts:60](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/parser.ts#L60)

A parse function of one BRO type: the whole entry, or with `select` only the
fields it names. It throws a [BROParseError](/docs/bro-xml-parser/reference/api/general/broparseerror/) for a document without a
namespace (`MISSING_NAMESPACE`), of another BRO type (`WRONG_BRO_TYPE`), of
another major version (`INCOMPATIBLE_VERSION`), or without a value its schema
requires (`MISSING_REQUIRED_FIELD`).

### Parameters

| Parameter | Type |
| ------ | ------ |
| `xmlText` | `string` |

### Returns

[`DataOf`](/docs/bro-xml-parser/reference/api/general/dataof/)\<`S`\>

### Example

```typescript
const cpt = parseCPT(xmlString, {
  select: { broId: true, conePenetrometerSurvey: { trajectory: { finalDepth: true } } },
});
cpt.conePenetrometerSurvey.trajectory.finalDepth; // number
```

## Call Signature

```ts
ParseMethod<M>(xmlText, options): SelectedOf<S, M>;
```

Defined in: [src/parser.ts:61](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/parser.ts#L61)

A parse function of one BRO type: the whole entry, or with `select` only the
fields it names. It throws a [BROParseError](/docs/bro-xml-parser/reference/api/general/broparseerror/) for a document without a
namespace (`MISSING_NAMESPACE`), of another BRO type (`WRONG_BRO_TYPE`), of
another major version (`INCOMPATIBLE_VERSION`), or without a value its schema
requires (`MISSING_REQUIRED_FIELD`).

### Type Parameters

| Type Parameter |
| ------ |
| `M` *extends* \| `true` \| \{ \[K in string \| number \| symbol\]?: Mask\<Inner\<ObjectOf\<S\>\>\[K\]\> \} |

### Parameters

| Parameter | Type |
| ------ | ------ |
| `xmlText` | `string` |
| `options` | [`SelectOptions`](/docs/bro-xml-parser/reference/api/general/selectoptions/)\<[`ObjectOf`](/docs/bro-xml-parser/reference/api/general/objectof/)\<`S`\>, `M`\> |

### Returns

[`SelectedOf`](/docs/bro-xml-parser/reference/api/general/selectedof/)\<`S`, `M`\>

### Example

```typescript
const cpt = parseCPT(xmlString, {
  select: { broId: true, conePenetrometerSurvey: { trajectory: { finalDepth: true } } },
});
cpt.conePenetrometerSurvey.trajectory.finalDepth; // number
```

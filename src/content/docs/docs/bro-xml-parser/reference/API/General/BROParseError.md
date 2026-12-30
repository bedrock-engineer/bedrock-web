---
title: BROParseError
prev: false
next: false
editUrl: false
---

# Class: BROParseError

Defined in: [src/types/index.ts:141](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L141)

A document the library refuses: what is wrong with it is in `code`. Other
errors are not about the document but about how the library was called (a
`select` mask with a field the type does not have) or the library itself (an
XPath its engine cannot evaluate); they are plain `Error`s.

## Extends

- `Error`

## Constructors

### Constructor

```ts
new BROParseError(message, details): BROParseError;
```

Defined in: [src/types/index.ts:145](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L145)

#### Parameters

| Parameter | Type |
| ------ | ------ |
| `message` | `string` |
| `details` | \{ \[`key`: `string`\]: `unknown`; `code`: [`BROParseErrorCode`](/docs/bro-xml-parser/reference/api/general/broparseerrorcode/); \} |
| `details.code` | [`BROParseErrorCode`](/docs/bro-xml-parser/reference/api/general/broparseerrorcode/) |

#### Returns

`BROParseError`

#### Overrides

```ts
Error.constructor
```

## Properties

| Property | Modifier | Type | Inherited from | Defined in |
| ------ | ------ | ------ | ------ | ------ |
| <a id="code"></a> `code` | `readonly` | [`BROParseErrorCode`](/docs/bro-xml-parser/reference/api/general/broparseerrorcode/) | - | [src/types/index.ts:142](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L142) |
| <a id="details"></a> `details` | `readonly` | `Record`\<`string`, `unknown`\> | - | [src/types/index.ts:143](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L143) |
| <a id="cause"></a> `cause?` | `public` | `unknown` | `Error.cause` | node\_modules/typescript/lib/lib.es2022.error.d.ts:24 |
| <a id="name"></a> `name` | `public` | `string` | `Error.name` | node\_modules/typescript/lib/lib.es5.d.ts:1074 |
| <a id="message"></a> `message` | `public` | `string` | `Error.message` | node\_modules/typescript/lib/lib.es5.d.ts:1075 |
| <a id="stack"></a> `stack?` | `public` | `string` | `Error.stack` | node\_modules/typescript/lib/lib.es5.d.ts:1076 |

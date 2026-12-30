---
title: BROParseErrorCode
prev: false
next: false
editUrl: false
---

# Type Alias: BROParseErrorCode

```ts
type BROParseErrorCode = 
  | "MALFORMED_XML"
  | "MISSING_NAMESPACE"
  | "UNKNOWN_BRO_TYPE"
  | "WRONG_BRO_TYPE"
  | "INCOMPATIBLE_VERSION"
  | "MISSING_ROOT"
  | "NOT_THE_REGISTRATION_OBJECT"
  | "MISSING_REQUIRED_FIELD";
```

Defined in: [src/types/index.ts:125](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/4d2f1daacf787f814c59343d97c1d19947879600/src/types/index.ts#L125)

What is wrong with a document that [BROParseError](/docs/bro-xml-parser/reference/api/general/broparseerror/) refuses:

- `MALFORMED_XML`: it is not well-formed XML (`details.line`, `details.column`
  where the parser gives them).
- `MISSING_NAMESPACE`: its root element has no namespace.
- `UNKNOWN_BRO_TYPE`: `parse` knows no BRO type of its namespace (`details.namespace`).
- `WRONG_BRO_TYPE`: it is not of the BRO type that was asked for
  (`details.expected`, `details.namespace`).
- `INCOMPATIBLE_VERSION`: it is of another major version than the library reads
  (`details.detectedVersion`, `details.supportedVersion`).
- `MISSING_ROOT`: it has no dispatch document.
- `NOT_THE_REGISTRATION_OBJECT`: its dispatch document holds another object
  than the type's registration objects (`details.found`, `details.expected`).
- `MISSING_REQUIRED_FIELD`: it lacks a value BRO requires (`details.missing`,
  and `details.warnings` of what was read).

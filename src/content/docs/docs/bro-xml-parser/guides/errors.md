---
title: Errors and warnings
description: What the parser refuses with a BROParseError, and what it reads with a warning.
sidebar:
  order: 4
---

The parser either refuses a document or reads it. It refuses a document it
cannot read as the BRO type you asked for, with a `BROParseError`. It reads a
document that has something it cannot use, such as a value in an unexpected
unit, and lists what it skipped in `meta.warnings`.

## Refused documents

A `BROParseError` has a `code` that says what is wrong, and `details` with what
the parser found:

```typescript
import { parseCPT, BROParseError } from "@bedrock-engineer/bro-xml-parser";

try {
  const cpt = parseCPT(xmlText);
} catch (error) {
  if (error instanceof BROParseError) {
    error.code; // "WRONG_BRO_TYPE"
    error.message; // "Not a CPT document: its namespace is http://www.broservices.nl/xsd/dsgmw/1.1"
  }
  throw error;
}
```

| Code                          | The document                                                            |
| ----------------------------- | ----------------------------------------------------------------------- |
| `MALFORMED_XML`               | is not well-formed XML (`details.line` and `details.column` where known) |
| `MISSING_NAMESPACE`           | has no namespace on its root element                                    |
| `UNKNOWN_BRO_TYPE`            | has a namespace of no BRO type the library reads (from `parse`)         |
| `WRONG_BRO_TYPE`              | is of another BRO type than the parse function's                        |
| `INCOMPATIBLE_VERSION`        | is of another major schema version than the library reads               |
| `MISSING_ROOT`                | has no dispatch document                                                |
| `NOT_THE_REGISTRATION_OBJECT` | holds another object than the type's registration objects               |
| `MISSING_REQUIRED_FIELD`      | lacks a value BRO requires (`details.missing` names it)                 |

Every refused document is a `BROParseError`. A plain `Error` is about how the
library was called, such as a `select` mask with a field the type does not have.

## Warnings

`meta.warnings` lists what the parser could not read, each with where in the
document it is:

```typescript
const cpt = parseCPT(xmlText);

for (const warning of cpt.meta.warnings) {
  console.warn(warning);
  // Number with unit "cm" instead of "m": "35.029" at conePenetrometerSurvey/trajectory/finalDepth
}
```

A value it could not read is `null` in the result. The warnings also list
elements or text in the document that the schema does not read, and a document
of another minor schema version than the one the library targets. The parser
logs nothing itself, so show or record the warnings as fits your app.

## Supported versions

`SUPPORTED_VERSIONS` gives the namespace and XSD release the library reads for
each BRO type:

| BRO type | Namespace     | XSD release |
| -------- | ------------- | ----------- |
| CPT      | `dscpt/1.1`   | 1.1.1       |
| BHR-GT   | `dsbhr-gt/2.1`| 2.1.2       |
| BHR-G    | `dsbhrg/3`    | 3.2.0       |
| GMW      | `dsgmw/1.1`   | 1.1.4       |
| GLD      | `dsgld/1.0`   | 1.0.0       |

A document of another minor version of the same major is read, with a warning.
One of another major version is refused with `INCOMPATIBLE_VERSION`.

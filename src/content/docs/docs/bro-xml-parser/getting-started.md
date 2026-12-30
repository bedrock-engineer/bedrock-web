---
title: Getting started
description: Install @bedrock-engineer/bro-xml-parser and parse a BRO XML document.
sidebar:
  order: 1
---

[`@bedrock-engineer/bro-xml-parser`](https://github.com/bedrock-engineer/bro-xml-parser-ts)
is a TypeScript parser for Dutch [Basisregistratie Ondergrond](https://basisregistratieondergrond.nl/)
(BRO) XML. It reads geotechnical, geological and groundwater data into plain
typed objects.

The BRO defines [many registration object types](https://basisregistratieondergrond.nl/inhoud-bro/registratieobjecten/).
This library reads five of them: CPT (cone penetration test), BHR-GT
(geotechnical borehole), BHR-G (geological borehole), GMW (groundwater
monitoring well) and GLD (groundwater level dossier). You can see it running on
real BRO data at [bro.bedrock.engineer](https://bro.bedrock.engineer/).

:::note
The library is pre-1.0. A minor version can contain breaking changes; the
[changelog](https://github.com/bedrock-engineer/bro-xml-parser-ts/blob/main/CHANGELOG.md)
lists them.
:::

## Install

```bash
npm install @bedrock-engineer/bro-xml-parser
```

In a browser that is all you need: the parser reads with the native `DOMParser`
and XPath. On Node.js, Cloudflare Workers and Deno, install two more packages,
which it reads with there:

```bash
npm install @xmldom/xmldom xpath
```

## Parse a document

The parser takes an XML string, so read the document however suits your setup:
`fetch` it in the browser, or read it from disk in Node.js.

```typescript
import { readFile } from "node:fs/promises";
import { parseCPT } from "@bedrock-engineer/bro-xml-parser";

const xmlText = await readFile("CPT000000099543.xml", "utf8");
const cpt = parseCPT(xmlText);

cpt.broId; // "CPT000000099543"
cpt.conePenetrometerSurvey.trajectory.finalDepth; // 7.439 (m)
```

There is a parse function per BRO type: `parseCPT`, `parseBHRGT`, `parseBHRG`,
`parseGMW` and `parseGLD`. Each refuses a document of another type. When you do
not know the type in advance, call `parse`. It detects the type from the
document's namespace, and the result's `broType` narrows it:

```typescript
import { parse } from "@bedrock-engineer/bro-xml-parser";

const data = parse(xmlText);

switch (data.broType) {
  case "CPT":
    console.log(data.conePenetrometerSurvey.trajectory.finalDepth);
    break;
  case "BHR-GT":
  case "BHR-G":
    console.log(data.boring.finalDepthBoring);
    break;
  case "GMW":
    console.log(data.monitoringTube.length, "tubes");
    break;
  case "GLD":
    console.log(data.observation.length, "observations");
    break;
}
```

`parse` carries the schemas of all five types. Importing only the functions you
use keeps the rest out of your bundle: `parseCPT` alone is about 8 kB gzipped
in a browser, `parse` about 24 kB.

## The same import everywhere

The package's export conditions choose the XML reader, so the import above works
on every runtime without configuration. Node.js, Workers and Deno (the `node`,
`workerd` and `deno` conditions) get the `@xmldom/xmldom` reader; browsers get
the native one.

To choose yourself, import from `@bedrock-engineer/bro-xml-parser/browser` or
`@bedrock-engineer/bro-xml-parser/xmldom`. A Web Worker needs this: bundlers
build it with the `browser` condition, but it has no `DOMParser`, so import
`/xmldom` there.

## What you get back

A parse function returns one object with BRO's own structure and names: the
`broId`, the parties and dates of the registration, the location, and the
investigation itself, such as `conePenetrometerSurvey` for a CPT or `boring` and
`boreholeSampleDescription` for a borehole. Two fields are the library's own:
`broType`, and `meta`, which holds the schema version of the document and the
warnings of the parse.

```typescript
cpt.meta;
// {
//   schemaVersion: "1.1",
//   schemaNamespace: "http://www.broservices.nl/xsd/dscpt/1.1",
//   warnings: [],
// }
```

Values come in a few shapes. A number whose unit BRO fixes is a plain number in
that unit. A code from a BRO list is a `Coded`, `{ code, codeSpace }`, which
`describe` turns into BRO's Dutch description:

```typescript
import { describe } from "@bedrock-engineer/bro-xml-parser/reference-codes";

const qualityClass = cpt.conePenetrometerSurvey.qualityClass;
// { code: "klasse2", codeSpace: "urn:bro:cpt:QualityClass" }

describe(qualityClass); // "Klasse 2 volgens volgens de bij 'sondeernorm' opgegeven norm"
```

## Next steps

[Read parsed results](/docs/bro-xml-parser/guides/results/) walks through the
shape of each BRO type. [Units, codes and locations](/docs/bro-xml-parser/guides/values/)
covers the value types. [Read only some fields](/docs/bro-xml-parser/guides/select/)
shows how to skip the parts of a document you do not need, and
[Errors and warnings](/docs/bro-xml-parser/guides/errors/) what the parser does
with a document it cannot fully read. The [API reference](/docs/bro-xml-parser/reference/)
lists every exported function and type.

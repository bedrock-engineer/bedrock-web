// Writes src/data/gef-spec.json: the tables on the GEF pages of the docs, taken
// from the spec tables in @bedrock-engineer/gef-parser, so the two can't differ.
//
//   node scripts/docs/generate-gef-tables.mjs <path to a built gef-parser-ts>

import { writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";

const parserPath = process.argv[2];
if (!parserPath) {
  throw new Error("Give the path to a built checkout of gef-parser-ts");
}
const load = (file) =>
  import(pathToFileURL(path.resolve(parserPath, "dist", file)).href);

const [cpt, bore, codes, coordinates, spec] = await Promise.all([
  load("cpt.js"),
  load("bore.js"),
  load("bore-codes.js"),
  load("coordinates-public.js"),
  load("gef-cpt-spec.js"),
]);

/** Table rows from an object keyed by number or code, in order */
const rows = (table, toRow) =>
  Object.entries(table)
    .sort(([a], [b]) => a.localeCompare(b, "en", { numeric: true }))
    .map(([id, item]) => toRow(id, item));

// The BRO and Belgian tables name the English text differently
const english = (item) => item.descriptionEn ?? item.description;

const toCodes = (list) =>
  list?.map(({ code, description }) => ({ code, text: description }));

const texts = (table) =>
  rows(table, (id, item) => ({
    id: Number(id),
    description: english(item),
    dutch: item.descriptionNl,
    codes: toCodes(item.standardizedCodes),
  }));

const variables = (table) =>
  rows(table, (id, item) => ({
    id: Number(id),
    description: english(item),
    dutch: item.descriptionNl,
    unit: item.unit,
    codes: item.options?.map(({ value, meaning }) => ({
      code: String(value),
      text: meaning,
    })),
  }));

const quantities = (table) =>
  rows(table, (id, item) => ({ id, item }))
    .filter(({ item }) => item.category !== "reserved")
    .map(({ id, item }) => ({
      id: Number(id),
      description: item.name,
      dutch: item.nameNl,
      unit: item.unit,
    }));

const isBelgian = ({ id }) => id >= 128;

// Drilling segments 1-10 repeat the same three numbers: one row for each kind
const isSegment = ({ id }) => id >= 31;

// The parser has the two intensities among the main colours
const { LI, DO, ...mainColors } = codes.MAIN_COLORS;

const boreCodeGroups = [
  ["Main colour", mainColors],
  ["Second colour", codes.SECONDARY_COLORS],
  ["Colour intensity", { LI, DO }],
  ["Sand median class", codes.SAND_MEDIAN_CLASSES],
  ["Sand spread", codes.SAND_SPREAD],
  ["Grain shape", codes.GRAIN_SHAPE],
  ["Gravel median class", codes.GRAVEL_MEDIAN_CLASSES],
  ["Gravel fraction", codes.GRAVEL_FRACTIONS],
  ["Peat amorphosity", codes.PEAT_AMORPHOSITY],
  ["Peat type", codes.PEAT_TYPES],
  ["Consistency", codes.CONSISTENCY],
  ["Sand compaction", codes.SAND_COMPACTION],
  ["Rock hardness", codes.ROCK_HARDNESS],
  ["Shell content", codes.SHELL_CONTENT],
  ["Calcium carbonate content", codes.CALCIUM_CONTENT],
  ["Glauconite content", codes.GLAUCONITE_CONTENT],
  ["Anthropogenic admixture", codes.ANTHROPOGENIC_ADMIXTURES],
  ["Layering", codes.LAYERING],
  ["Geological interpretation", codes.GEOLOGICAL_INTERPRETATION],
  ["Stratigraphic unit", codes.STRATIGRAPHIC_UNITS],
];
const soilCodeGroups = [
  ["NEN 5104", codes.NEN5104_SOIL_CODES],
  ["Not standardised", codes.NON_STANDARD_SOIL_CODES],
  ["Additional", codes.ADDITIONAL_SOIL_CODES],
];
const toCodeRows = (groups) =>
  groups.flatMap(([kind, table]) =>
    Object.entries(table).map(([code, text]) => ({ kind, code, text })),
  );

const boreTexts = rows(bore.boreMeasurementTextVariables, (id, item) => ({
  id: Number(id),
  description: item.description,
  codes: toCodes(item.standardizedCodes),
}));

const data = {
  coordinateSystems: rows(
    coordinates.COORDINATE_SYSTEMS,
    (code, { nameEn, country, epsg }) => ({
      code,
      name: nameEn,
      country: country === "N/A" ? undefined : country,
      epsg: epsg ?? undefined,
    }),
  ),
  heightSystems: rows(
    coordinates.HEIGHT_SYSTEMS,
    (code, { abbreviation, nameEn, country }) => ({
      code,
      abbreviation: abbreviation ?? undefined,
      name: nameEn,
      country: country === "N/A" ? undefined : country,
    }),
  ),
  cpt: {
    quantities: quantities(cpt.cptColumnQuantities).filter(
      (row) => !isBelgian(row),
    ),
    variables: variables(spec.cptMeasurementVariables),
    texts: texts(spec.cptMeasurementTextVariables),
    broVariables: variables(cpt.broMeasurementVariables),
    broTexts: texts(cpt.broMeasurementTextVariables),
    votbVariables: variables(cpt.votbMeasurementVariables),
    votbTexts: texts(cpt.votbMeasurementTextVariables),
    belgianQuantities: quantities(cpt.cptColumnQuantities).filter(isBelgian),
    belgianVariables: variables(cpt.belgianMeasurementVariables),
    belgianTexts: texts(cpt.belgianMeasurementTextVariables),
  },
  bore: {
    variables: rows(bore.boreMeasurementVariables, (id, item) => ({
      id: Number(id),
      description: item.description,
      unit: item.unit,
    })).filter((row) => !isSegment(row)),
    texts: boreTexts.filter((row) => !isSegment(row)),
    drillingMethods: boreTexts
      .find(({ id }) => id === 31)
      .codes.map(({ code, text }) => ({ code, text })),
    soilCodes: toCodeRows(soilCodeGroups),
    layerCodes: toCodeRows(boreCodeGroups),
  },
};

const target = new URL("../../src/data/gef-spec.json", import.meta.url);
await writeFile(target, `${JSON.stringify(data, null, 2)}\n`);

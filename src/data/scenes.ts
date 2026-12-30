// The 3D pages at /demos/<id>. Their models are written by scripts/bim-demos/build.py.
import type { Point } from "@bedrock-engineer/kijkdoos";

export interface SceneLayer {
  /** The name of the file in public/models/<scene>/, without .glb.gzip */
  file: string;
  label: string;
  /** The colors to show beside the label: one, or the steps of a scale */
  colors: string[];
  /** What the first and the last color stand for */
  scale?: [first: string, last: string];
  /** Not shown until the visitor turns it on */
  hidden?: boolean;
}

export interface Scene {
  id: string;
  title: string;
  description: string;
  /** The coordinate system of the models, in metres */
  crs: { code: string; proj4: string };
  center: Point;
  /** The width and depth of the area in metres */
  size: number;
  /** Show the ground with OpenStreetMap on it. Without it the models float. */
  map: boolean;
  camera: { position: Point; target: Point };
  layers: SceneLayer[];
  source: string;
}

export const scenes: Scene[] = [
  {
    id: "hk-kaitak",
    title: "Kai Tak, Hong Kong",
    description:
      "Boreholes from Kai Tak with SPT results and weathering grades, among the road tunnels and the buildings above them.",
    crs: {
      code: "EPSG:2326",
      proj4:
        "+proj=tmerc +lat_0=22.3121333333333 +lon_0=114.178555555556 +k=1 +x_0=836694.05 +y_0=819069.8 +ellps=intl +towgs84=-162.619,-276.959,-161.764,0.067753,-2.24365,-1.15883,-1.09425 +units=m +no_defs +type=crs",
    },
    center: [838_800, 819_840, 4.8],
    size: 8000,
    map: true,
    camera: {
      position: [838_960, 819_540, 150],
      target: [838_690, 820_040, -10],
    },
    layers: [
      { file: "building", label: "Building design", colors: ["#b3b3b3"] },
      {
        file: "spt",
        label: "SPT N-value",
        colors: ["#0d0887", "#7e03a8", "#cc4778", "#f89540", "#f0f921"],
        scale: ["0", "100"],
      },
      {
        file: "weathering",
        label: "Weathering grade",
        colors: ["#d6efb3", "#73c8bd", "#2498c1", "#234da0"],
        scale: ["II", "V"],
      },
      { file: "tunnels", label: "Road tunnels", colors: ["#b3b3b3"] },
      { file: "site", label: "Site", colors: ["#ffc933"] },
      {
        file: "surroundings",
        label: "Buildings around it",
        colors: ["#b3b3b3"],
      },
    ],
    source: "Ground investigation data: AGS files, read with bedrock-ge",
  },
  {
    id: "nz-weka-hills",
    title: "Weka Hills",
    description:
      "A Leapfrog ground model of a made-up place in New Zealand, with its boreholes, a tunnel and a road. Turn on the limestone to put the hill back on the tunnel.",
    // The place doesn't exist. The viewer needs a CRS, and the coordinates look like this one's.
    crs: {
      code: "EPSG:2193",
      proj4:
        "+proj=tmerc +lat_0=0 +lon_0=173 +k=0.9996 +x_0=1600000 +y_0=10000000 +ellps=GRS80 +towgs84=0,0,0,0,0,0,0 +units=m +no_defs +type=crs",
    },
    center: [1_165_170, 4_890_030, 230],
    size: 12_000,
    map: false,
    camera: {
      position: [1_171_000, 4_882_500, 3500],
      target: [1_164_900, 4_889_300, 0],
    },
    layers: [
      {
        file: "boreholes",
        label: "Boreholes",
        colors: ["#5fbef7", "#4c9973", "#852fc7"],
      },
      { file: "tunnel", label: "Tunnel", colors: ["#ffbf00"] },
      { file: "road", label: "Road", colors: ["#b3b3b3"] },
      { file: "alluvium", label: "Alluvium", colors: ["#ffea2a"] },
      {
        file: "limestone",
        label: "Limestone",
        colors: ["#a2dffb"],
        hidden: true,
      },
      { file: "siltstone", label: "Siltstone", colors: ["#93cab1"] },
      { file: "vein-1", label: "Vein 1", colors: ["#ffe0e5"] },
      { file: "vein-2", label: "Vein 2", colors: ["#ffaad9"] },
      { file: "granodiorite", label: "Granodiorite", colors: ["#93fb9b"] },
      { file: "basement", label: "Basement", colors: ["#bd76e3"] },
    ],
    source: "Ground model: Leapfrog Works training by Seequent",
  },
];

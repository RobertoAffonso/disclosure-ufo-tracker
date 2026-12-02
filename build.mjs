// Builds site/index.html from src/disclosure.html by inlining the world map and the NUFORC sample,
// so the deployed site is a single self-contained file.
// `node build.mjs --artifact` also writes build/artifact.html (no document head) for claude.ai artifacts.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";

const at = p => new URL(p, import.meta.url);
const read = p => readFileSync(at(p), "utf8").replace(/^﻿/, "");

const page = read("./src/disclosure.html")
  .replace("/*__ATLAS__*/null", () => read("./data/countries-110m.json").trim())
  .replace("/*__NUFORC__*/[]", () => read("./data/nuforc_sample.json").trim().replaceAll("</", "<\\/"));

const head = `<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Disclosure: a just-for-fun globe of simulated UFO sightings and replayed NUFORC reports. Entertainment only.">
`;

mkdirSync(at("./site/"), { recursive: true });
writeFileSync(at("./site/index.html"), head + page);
console.log("wrote site/index.html");

if (process.argv.includes("--artifact")) {
  mkdirSync(at("./build/"), { recursive: true });
  writeFileSync(at("./build/artifact.html"), page);
  console.log("wrote build/artifact.html");
}

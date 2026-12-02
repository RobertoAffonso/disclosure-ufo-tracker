# Disclosure

A just-for-fun "UFO contact monitor": a rotating globe in the style of a sci-fi strategy game's world map. It plants red UFO markers where sightings and abductions are "reported", flags every region with a contact count, and runs a pole-to-pole scan band over the planet.

> **Full disclosure:** this is a toy. It is not a real UFO tracker, it is not a serious app, and it should only be taken for entertainment purposes. Nothing in it is a live feed.

## Features

- **Two data sources**
  - **Generated:** random sightings, radar contacts, close encounters and abductions, clustered around famous sighting spots (Roswell, Rachel NV, Rendlesham Forest, Varginha, Hessdalen and more). None of it is real.
  - **NUFORC data:** replays a 4,000-report sample of real, unverified witness reports to the National UFO Reporting Center (1995–2023), shown as if they were arriving now.
- **Continent and country filter:** track a single continent or country. The globe zooms to it and new contacts appear only inside it.
- **Strategy-game look:** a scan band that lights up a hex grid as it travels pole to pole, a live day/night terminator, region flags, a contact log and alert banners.
- **About page** with the full disclaimer and credits. Open it from the header, or add `#about` to the address.

## Run it

Open `site/index.html` in a web browser. It's a single self-contained file. It needs an internet connection the first time it loads, to fetch D3, topojson-client and the fonts from public CDNs.

## Project layout

| Path | What it is |
|---|---|
| `src/disclosure.html` | The page source: markup, styles and script |
| `data/countries-110m.json` | World map (Natural Earth 1:110m, via world-atlas) |
| `data/nuforc_sample.json` | The 4,000-report NUFORC sample used by "NUFORC data" mode |
| `build.mjs` | Inlines the two data files into the page and writes `site/index.html` |
| `site/index.html` | The built, deployable page. Commit it after each build. |
| `tools/build_nuforc.py` | Regenerates `data/nuforc_sample.json` from the raw TidyTuesday CSVs |

## Build

Requires [Node.js](https://nodejs.org/) 18 or newer.

```bash
npm run build
```

`node build.mjs --artifact` also writes `build/artifact.html`, a version without the document head, for publishing as a claude.ai artifact.

## Regenerate the NUFORC sample

Download `ufo_sightings.csv` and `places.csv` from the [TidyTuesday 2023-06-20 dataset](https://github.com/rfordatascience/tidytuesday/tree/main/data/2023/2023-06-20) into one folder, then run:

```bash
python tools/build_nuforc.py path/to/csv-folder data/nuforc_sample.json
```

The sample uses a fixed random seed, so the same input gives the same output.

## Deploy

The site is one static file. To deploy with [Netlify Drop](https://app.netlify.com/drop), drag the `site` folder onto the page. Any static host works the same way.

## Credits

- Real reports: the [National UFO Reporting Center](https://nuforc.org), via the TidyTuesday dataset. Report text belongs to NUFORC and the original witnesses and is included for non-commercial, educational use.
- World map: [Natural Earth](https://www.naturalearthdata.com/) via [world-atlas](https://github.com/topojson/world-atlas).
- Rendering: [D3](https://d3js.org) and [topojson-client](https://github.com/topojson/topojson-client).
- Fonts: Oxanium, Barlow and Share Tech Mono, from Google Fonts.
- Created using [Claude Code](https://www.anthropic.com/claude-code), Anthropic's AI coding tool.

Not affiliated with any game, game publisher, reporting center or government agency.

## License

The code is released under the [MIT License](LICENSE). The bundled data keeps its own terms: the world map is public domain (Natural Earth), and the NUFORC report text belongs to NUFORC and the original witnesses.

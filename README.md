# NYC Hydrant Density Map

Interactive choropleth web map showing fire hydrant density across New York City neighborhoods, built with **MapLibre GL JS** and **PMTiles**.

## Quick Start

```bash
git clone https://github.com/kollaSrinivas369/nyc-hydrant-map.git
cd nyc-hydrant-map
python3 serve.py 8080
```

Open **http://localhost:8080** in your browser.

> **Why `serve.py` instead of `python3 -m http.server`?**
> PMTiles works by fetching specific byte ranges from the tile archive using HTTP Range requests. Python's built-in `http.server` does not reliably support Range requests on all platforms. `serve.py` is a lightweight wrapper that adds proper Range request handling.

## Files

| File | Description |
|------|-------------|
| `index.html` | Self-contained MapLibre web map (no build tools needed) |
| `neighborhood_density.pmtiles` | Pre-built vector tile archive (~220 KB) |
| `serve.py` | Local HTTP server with Range request support for PMTiles |

## Features

- **Choropleth fill** — Neighborhoods colored yellow-to-red by hydrants per km²
- **Hover highlight** — Bold outline on the neighborhood under the cursor
- **Click popup** — Neighborhood name, borough, hydrant count, area, and density
- **Legend** — Color scale in the bottom-left corner

## Technologies

- [MapLibre GL JS](https://maplibre.org/) v5.21.0
- [PMTiles](https://protomaps.com/docs/pmtiles) v4.4.0
- [Carto Voyager](https://carto.com/basemaps/) raster basemap

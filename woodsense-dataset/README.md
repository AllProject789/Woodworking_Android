# WoodSense Projects Dataset

Structured, normalized metadata for **55 woodworking projects** (IDs `P1006`–`P1437`) — difficulty,
time, finished dimensions, wood types, tools, materials, shopping lists, images and plan links — in
one consistent, validated schema. Built for app/catalogue consumption.

> ⚠️ **Data-usage notice — read [`DATA_NOTICE.md`](DATA_NOTICE.md) before publishing.** This metadata
> describes projects from the third-party **WoodSense** app (Next Vision Limited). It contains **factual
> metadata only** — no copyrighted step-by-step instructions or plan PDF contents. Image/PDF fields are
> **URLs to the vendor's CDN**, not copies. Redistribution may be restricted by the app's Terms; keep
> this repo **private** unless you have permission.

## Contents
```
woodsense-dataset/
├── README.md
├── DATA_NOTICE.md                 # usage / copyright boundary
├── data/
│   ├── woodsense_projects.json    # master — all 55 projects
│   ├── projects/<ID>.json         # one file per project (55)
│   ├── categories.json            # category → project ids
│   ├── tools.json                 # tool → image + projects used in
│   ├── materials.json             # material → projects used in
│   └── validation_report.json     # machine-readable checks
├── schema/
│   └── project.schema.json        # JSON Schema (draft-07) for one project
├── analysis/
│   ├── summary.json               # coverage + distributions (category/difficulty/time/tools…)
│   └── woodsense_projects.csv     # flat, one row per project (for spreadsheets / quick analysis)
└── docs/
    ├── SCHEMA.md                  # field-by-field schema reference
    ├── VALIDATION_REPORT.md       # integrity + coverage
    ├── MISSING_DATA.md            # explicit gaps, nothing invented
    └── COLLECTION_METHOD.md       # how the data was obtained + provenance
```

## The data at a glance
- **55** projects · **12** categories · **38** distinct tools · **115** distinct materials
- Categories (top): Storage 24 · Outdoor 24 · Living Room 11 · Studio/Kitchen 6 each
- Difficulty: Easy 20 · Moderate 23 · Advanced 12
- Build time: ≤4h 2 · 5–12h 22 · 13–40h 28 · >40h 3
- Most common tools: Carpenter's Pencil (55), Tape Measure (54), Power Drill (50), Miter Saw (33)

## Field coverage (of 55)
| category | difficulty | time | size | wood | tools | materials | shopping | images | pdf |
|---|---|---|---|---|---|---|---|---|---|
| 55 | 55 | 55 | 54 | 54 | 55 | 54 | 54 | 55 | 53 |

(`parts`/cut-list dimensions are intentionally omitted — see DATA_NOTICE; `finished_size`/`wood` 54 =
P1437 has none in-app; `materials` 54 = P1256 shows none; `pdf` 53 = P1200/P1374 have no plan URL.)

## Project schema (summary)
Each project: `id`, `title`, `category`/`categories`, `difficulty`, `estimated_time_hours`,
`finished_size{l,w,h,raw}`, `wood_types[]`, `tools[{name,image_url}]`,
`materials[{name,quantity,spec}]`, `shopping_list[{item,quantity,stock_size}]`, `images[{url,type}]`,
`pdf_plan{url,available}`, `counts`, `sections_available`, `provenance`, `collection_status`.
Full reference: [`docs/SCHEMA.md`](docs/SCHEMA.md) · machine schema: [`schema/project.schema.json`](schema/project.schema.json).

**Conventions:** quantities are **strings** (values like `"several"`, `"1 box"` occur); `null` = unknown
(never fabricated); empty array = verified empty; `×` is U+00D7. Every field carries a `provenance` tag
(`device_ui` / `api_capture` / `not_collected…`).

## Usage
```python
import json
data = json.load(open("data/woodsense_projects.json"))
for p in data["projects"]:
    print(p["id"], p["title"], p["difficulty"], len(p["materials"]), "materials")
```
Validate against the schema:
```bash
pip install check-jsonschema
check-jsonschema --schemafile schema/project.schema.json data/projects/*.json
```

## Provenance & integrity
55/55 IDs, no duplicates, every field provenance-tagged, valid JSON, **no copyrighted step/plan text**.
Collected by driving the authenticated app UI (metadata only) + the app's own API responses for
image/PDF URLs. One source conflict (P1405) resolved to the live app values. Two projects (P1377,
P1405) share an identical catalogue title → `collection_status: AMBIGUOUS`. Details in
[`docs/VALIDATION_REPORT.md`](docs/VALIDATION_REPORT.md) and [`docs/COLLECTION_METHOD.md`](docs/COLLECTION_METHOD.md).

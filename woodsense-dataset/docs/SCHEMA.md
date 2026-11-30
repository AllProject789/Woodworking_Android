# WoodSense — final dataset schema

The app-ready dataset lives in `app_dataset/`. Every project uses ONE normalized schema, in both
the master file and the per-project files. Built by `scripts/build_app_dataset.py` from the UI spine
+ `final/*` (API) + `device_remaining_data/extended_collection/items_all.json` (UI item values).

## Files
| File | Contents |
|---|---|
| `app_dataset/woodsense_projects.json` | `{ "_meta":{…}, "projects":[ Project × 55 ] }` — master |
| `app_dataset/projects/<id>.json` | one `Project` object per project (same schema) |
| `app_dataset/categories.json` | category → project_ids |
| `app_dataset/tools.json` | tool → image_url + used_in[] (deduped across catalogue) |
| `app_dataset/materials.json` | material name → project_ids |
| `app_dataset/dataset_manifest.json` | file list, sources, boundary note |
| `app_dataset/validation_report.json` | counts, coverage, conflicts, provenance breakdown |

## Project object
```jsonc
{
  "id": "P1047",                         // WoodSense ID, primary key everywhere
  "title": "Two-Tier Wooden Desktop Shelf",
  "category": "Office",                  // first of categories[]; null if unknown
  "categories": ["Office","Storage"],    // from final_project_index (API)
  "difficulty": "Easy",                  // Easy | Moderate | Advanced
  "estimated_time_hours": 8,             // int parsed from "8 hours"; null if absent
  "estimated_time_raw": "8 hours",
  "finished_size": {"l":600,"w":200,"h":266,"raw":"600×200×266mm"}, // null if absent in app
  "wood_types": ["Pine Edge-Glued Board"],       // split on / and ,
  "tools":     [ {"name":"Panel Saw","image_url":"https://…"} ],   // names 55/55; images where API has them
  "materials": [ {"name":"Wood Glue","quantity":"1","spec":null} ],// quantity is a STRING ("several","1 box" occur)
  "shopping_list": [ {"item":"Plywood","quantity":"1","stock_size":"2440×1220×18 mm"} ],
  "parts":     [ {"code":"A","dimensions":"…","quantity":"…"} ],   // API only (copyright-gated UI path); usually []
  "images":    [ {"url":"…","type":"main_image","id":"…"} ],
  "pdf_plan":  {"url":"https://….pdf","available":true},           // URL/metadata only — contents NOT fetched
  "video":     {"available":false,"url":null},
  "counts":    {"tools":6,"materials":2,"shopping":2,"cutting_parts":1,
                "materials_declared":2,"shopping_declared":2},     // declared = what the app's count showed
  "sections_available": {"equipment":true,"materials":true,"shopping_list":true,
                "cad_plans":true,"cutting_list":true,"guided_build":true,"pdf":true,"video":false},
  "provenance": {"metadata":"device_ui","category":"api_capture","tools":"device_ui+api_images",
                "materials":"device_ui|api_capture|not_collected|none",
                "shopping_list":"device_ui|not_collected|none",
                "parts":"api_capture|not_collected_copyright_gated|unobserved|none",
                "images":"api_capture","pdf_plan":"api_capture",
                "construction_steps":"not_collected_copyright_gated"},
  "collection_status": "COMPLETED"       // or AMBIGUOUS (duplicate catalogue title, e.g. P1377/P1405)
}
```

## Conventions / rules (as built)
1. Consistent field names; arrays for multiple items; empty array = verified empty, not unknown.
2. Numbers: `estimated_time_hours` and `finished_size.l/w/h` are ints. **Quantity is a string** on
   purpose — the app shows non-numeric quantities ("several", "1 box").
3. `null` = unknown scalar; never fabricated. Count unobserved → `null`, never `0`.
4. Every field carries a `provenance` tag; nothing is silently dropped.
5. Source preference for `materials`: API (clean, structured) where captured (11), else device UI (44).
   Genuine source conflicts (live app newer than API, e.g. P1405) are listed in `validation_report.json`.
6. `×` in dimensions is U+00D7.

## Boundary
Factual metadata only. `construction_steps` and PDF **contents** are never collected (Next Vision
Limited license: private non-commercial use only). `pdf_plan.url` is metadata, not content.

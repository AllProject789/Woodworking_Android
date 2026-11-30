# WoodSense — missing data report

What is NOT fully present in `app_dataset/`, per field, with the reason and whether it's recoverable.
Nothing here is fabricated; every gap is explicit in the data (provenance tag or empty array).

## By field
| Field | Missing for | Reason | Recoverable? |
|---|---|---|---|
| materials (item values) | P1256 | app genuinely shows 0 material items (count 0) | N/A — not a miss |
| finished_size | P1437 | app shows no Finished-Size card for this project | N/A — absent in app |
| wood_types | P1437 | wood field empty in app | N/A — absent in app |
| pdf_plan URL | P1200, P1374 | no PDF URL in the API capture | Only if the app exposes a PDF for them |
| parts (cut dimensions/qty) | 54/55 (all but P1256) | **copyright-gated**: the only UI path is the guided-build step flow (step prose) | Not without a license from Next Vision Limited |
| tool images | 281/461 tool rows | API tool-image URLs exist for only some tools | Partially (names are complete for all 55) |
| construction steps | 55/55 | **not collected by policy** (copyrighted) | Not without a license |

## Source conflicts (RESOLVED)
- **P1405** (Minimalist Slatted Outdoor Chair): the live app is newer than the API capture, so this
  project now uses the **device UI (live) values** (Self-Tapping Screws, Brad Nails, Sandpaper, Outdoor
  Wood Wax Oil). `provenance.materials = device_ui`; recorded in `validation_report.json` as
  `resolved_to_device_ui`.

## Ambiguous (identical catalogue title)
- **P1377** and **P1405** both titled "Minimalist Slatted Outdoor Chair". Search cannot tell them
  apart, so each got data from whichever card opened (both returned identical items). Both are flagged
  `collection_status: AMBIGUOUS`. To resolve, open each by a non-title route (e.g. deep link / ordering)
  and compare — otherwise treat their item values as possibly interchangeable.

## Not a gap (explicitly complete)
category, difficulty, estimated_time, tools (names), images, section availability, counts — 55/55.
**Materials & shopping item values now 54/55** (P1387 recovered; P1256 genuinely has none).

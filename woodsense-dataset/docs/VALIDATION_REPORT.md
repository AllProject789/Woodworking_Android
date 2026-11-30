# WoodSense — dataset validation report

Automated checks on `app_dataset/woodsense_projects.json` (regenerated 2026-11-30, final). 
Machine-readable copy: `app_dataset/validation_report.json`.

## Integrity checks
| Check | Result |
|---|---|
| Expected / actual project IDs | 55 / 55 ✅ |
| Duplicate IDs | none ✅ |
| Every field has provenance | yes ✅ |
| Valid JSON (master + 55 per-project) | yes ✅ |
| Copyright step-prose in outputs | none ✅ (grep-checked) |
| Source conflicts | 1 (P1405, resolved to live UI) |

## Field coverage (of 55)
| Field | Present | Note |
|---|---|---|
| category | 55/55 | — |
| difficulty | 55/55 | — |
| estimated_time_hours | 55/55 | — |
| finished_size | 54/55 | P1437 absent in app |
| wood_types | 54/55 | P1437 empty in app |
| tools | 55/55 | — |
| materials | 54/55 | P1256 shows 0 items |
| shopping_list | 54/55 | P1256 none |
| parts | 1/55 | copyright-gated (API only) |
| images | 55/55 | — |
| pdf_plan | 53/55 | P1200,P1374 no URL |

## Provenance breakdown
| Field | Sources |
|---|---|
| materials | {'none': 1, 'api_capture': 10, 'device_ui': 44} |
| shopping_list | {'device_ui': 54, 'none': 1} |
| tools | {'device_ui+api_images': 27, 'device_ui': 28} |
| parts | {'api_capture': 1, 'unobserved': 9, 'not_collected_copyright_gated': 45} |
| category | {'api_capture': 55} |
| pdf_plan | {'api_capture': 53, 'none': 2} |

## Source conflicts (resolved)
- **P1405** (materials): API-only=['Wood Glue', 'Wood Wax Oil'] · UI-only=['Brad Nails', 'Outdoor Wood Wax Oil', 'Sandpaper'] → **resolved_to_device_ui (live app newer)**.

## Relationship / integrity
- All project→item relationships keyed by `id`; no orphans.
- Image URLs present for all 55; all PDF URLs well-formed where present.
- AMBIGUOUS (identical catalogue title): ['P1377', 'P1405'] — both titled 'Minimalist Slatted Outdoor Chair'.
- Missing info is explicit (empty array + provenance tag); nothing invented.
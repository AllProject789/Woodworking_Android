# WoodSense — How the data was obtained

A single reference for **where every piece of WoodSense data in this project came from**, the
method used at each stage, what it produced, and what is verified vs. inferred. Written 2026-11-27.

- **App:** WoodSense: Craft & Identifier — `com.woodworkingplan.woodidentify` v1.1.0
- **Operator:** Next Vision Limited (built on Glority's app platform)
- **Device:** OPPO CPH2823 (Android 16 / SDK 36), wireless ADB `30.0.255.143:5555`, shell uid 2000,
  `ro.build.type=user`, non-debuggable, no root
- **API host:** `https://app-service.woodsensepro.com`
- **Scope:** 55 discovered projects (IDs `P1006 … P1437`)

---

## TL;DR — two data layers

1. **API-capture layer (truncation-limited)** — the original field content (steps, parts,
   materials, tools, images, PDF URLs). Obtained from the app's decrypted API responses as logged
   to Android logcat. **Truncated at ~4 KB** by logcat, so most large fields are incomplete.
   → lives in the top-level `*.json`, `second_pass/`, and `final/`.
2. **Device-UI layer (complete section availability + metadata)** — obtained by **navigating the
   real app UI** and reading what it renders. Complete for all 55, but **metadata/counts only** —
   it deliberately does **not** carry the copyrighted step/plan text.
   → lives in `device_remaining_data/`.

The current authoritative file is
`device_remaining_data/all_55_projects_ui_metadata.json`.

---

## Stage 1 — Original API capture (logcat)  →  top-level `*.json`

**How:** The app decrypts each API response inside `ParseInterceptor` and emits the whole body in
a single `Log.d("ParseInterceptor","decrypted response: " + <json>)`. On an authorized, logged-in
device we captured those log lines with `adb logcat` while navigating the app, then parsed the JSON.

**Why it's limited:** Android's `logd` caps a single log payload at **4068 bytes** (verified live
with `adb logcat -g` → `max payload is 4068 B`). The cap is applied at *write* time, so everything
past ~4 KB of each response was never written to the log and cannot be recovered from it.

**Produced:** `wood_sense_projects.json`, `wood_sense_project_details.json`,
`wood_sense_categories.json`, `wood_sense_images.json`, the per-field
`all_project_{steps,tools,materials,images,pdf_plans}.json`, and the consolidated
`all_projects_complete.json` (the canonical **id → title** list for the 55).

**Reliable?** Project-level metadata (title, difficulty, dimensions, categories, image/PDF URLs):
yes. Large arrays (steps, cut lists, full materials/tools): truncated/incomplete.

---

## Stage 2 — Second pass  →  `second_pass/*_recovered.json`

**How:** Re-navigated and re-captured each project's detail, re-parsing per field to recover as
much as the 4 KB window allowed, with a `recovery_source_audit.json` recording provenance.
**Same logcat method, same 4 KB ceiling** — it improved coverage of the *head* of each response
but could not pass the truncation point.

---

## Stage 3 — Final consolidation  →  `final/*.json`

**How:** Merged stages 1–2 into the canonical API-era dataset and scored coverage. No new capture —
this is a consolidation/audit step.

**Produced:** `final_projects.json`, `final_project_index.json`, per-field
`final_{steps,parts,tools,materials,images,videos,pdf_plans}.json`,
`final_completeness_matrix.json`, `final_project_completeness.json` (the origin of the
"steps 0/55, parts 1/55, tools 27/55 …" counts), `endpoint_inventory.json`,
`final_source_audit.json`.

---

## Stage 4 — Complete-response recovery attempt (FAILED)  →  `complete_recovery/`

**Goal:** get the *untruncated* response bodies. **Outcome: not achievable under authorized
constraints.** Every route was tested and recorded, not assumed:

| Route | Result | Evidence |
|---|---|---|
| App internal cache `NetworkFileCache` (`cacheDir/<userId>/apis/<api>/api_<md5>`, full body on disk) | **unreadable** | `ls /data/user/0/<pkg>/` → Permission denied (uid 2000); `run-as` → "package not debuggable"; no root |
| `adb backup` | **disabled** | `dumpsys package` shows `allowBackup=false` |
| External storage | **empty** | app's `/sdcard/Android/data/<pkg>/` holds no API cache |
| Better logcat capture | **impossible** | 4068 B cap is at write time (`adb logcat -g`) |
| Signed API replay | **excluded** | needs forging `SIGNATURE` via native crypto = auth bypass |

Verified directly against the decompiled source `NetworkFileCache.java` / `ParseInterceptor.java`.
`complete_projects.json` was left with **0 records** on purpose (no truncated body relabeled as
complete).

---

## Stage 5 — Authorized-export investigation  →  `authorized_export_investigation/`

**How:** Searched the decompiled app for any legitimate in-app export (FileProvider, share,
ContentProvider, SAF, debug tool) — none exports response bodies. Computed the *expected* cache
filenames from the source formula `api_ + MD5(Gson().toJson(getParams()))` using a real JVM.

**Produced:** `cache_filename_mapping.json` — **computed, not verified** on-device (the cache dir
is unreadable). Also drafted a vendor licensing request (markdown).

---

## Stage 6 — Device UI inventory (CURRENT)  →  `device_remaining_data/`

**How — this is the method that produced the current dataset:**

1. **Drive the real app** over ADB on the authenticated device (no API/cache/source extraction).
2. For each project: open **Inspiration → search**, type the title, open the result (a
   **title-match gate** confirms the right project opened, else retry — so no wrong/failed project
   is ever recorded as data).
3. **Read the screen, two ways:**
   - `adb exec-out screencap -p` → a PNG saved under `screenshots/<ID>/` (evidence).
   - `adb shell uiautomator dump` → the screen's **text nodes**, parsed programmatically for the
     metadata (difficulty, time, finished size, wood type, tool list, shopping list, materials,
     section presence). Text extraction is why 55 projects could be inventoried without a human
     reading 280 screenshots.
4. Scroll the detail (Equipment → Materials → Shopping List → Plans), then tap **Start → Cutting
   List** to confirm the guided build and count parts.
5. `parse_meta()` turns the merged text into one record; the batch writes **incrementally** after
   every project, so progress survives any failure.

**Tooling:** `scratchpad/wsdrive.py` (ADB driver + parser), `scratchpad/batch.py` (loop +
incremental save), monitored via the progress log.

**Produced:**
- `all_55_projects_ui_metadata.json` — **authoritative current dataset** (55 projects)
- `all_55_projects_inspection_status.json` — per-project status (all COMPLETED)
- `all_55_projects_screen_inventory.md` — human-readable table
- `device_capture_index.json` — screenshot manifest + run info
- `updated_completeness_report.md` — before/after coverage
- `screenshots/<ID>/*.png` — ~280 evidence screenshots

**Reliable vs. unobserved (honesty rules applied):**
- Reliably captured: difficulty, estimated time, finished size, wood type, equipment list +
  count, shopping list, materials, CAD/plans presence, guided-build presence, PDF presence.
- `cutting_list_part_count`: captured opportunistically (**47/55**); where the sub-screen didn't
  render it is **null = unobserved, not zero**.
- `visible_step_count`: **not collected by choice** (step flow = copyrighted content; only its
  reachability is recorded).
- `category`: not shown on the detail header → null unless known from stage 1.
- Field *genuinely absent in app* ≠ capture miss: e.g. **P1437** truly shows no Finished Size and
  an empty Wood Type (verified from its screenshot) — recorded as absent, not failed.

---

## What was NOT done (boundaries held throughout)

- **No** root, Frida, APK repackaging/re-signing, signature forgery, auth bypass, private-API
  replay, or internal-cache extraction.
- **No** reinstall / data-clear / logout / reset — the authenticated session was preserved across
  every stage.
- **No** download, transcription, or reproduction of the **53 copyrighted plan PDFs** or the
  step-by-step construction instructions. Only metadata, section availability, counts, dimensions,
  and completeness were recorded — the app's Terms permit private, non-commercial use only; any
  commercial/redistribution use requires a license from Next Vision Limited
  (`authorized_export_investigation/vendor_authorization_request.md`).

---

## One-line provenance per data type

| Data | Best source today | Method | Complete? |
|---|---|---|---|
| id → title (the 55) | `all_projects_complete.json` | logcat API | yes |
| difficulty / time / dimensions / wood | `device_remaining_data/all_55_projects_ui_metadata.json` | app UI text | 54–55/55 |
| tools / equipment | same (UI) | app UI text | 55/55 |
| materials / shopping list | same (UI) | app UI text | 54–55/55 |
| section availability (CAD, cutting, guided, PDF) | same (UI) | app UI | 54–55/55 |
| cutting part counts | same (UI) | app UI (Start→Cutting List) | 47/55 captured |
| full step text / cut lists / plan PDFs | **not collected** | — (copyrighted) | n/a |
| image & PDF URLs | `final/final_{images,pdf_plans}.json` | logcat API | URLs yes; content not fetched |

# Data usage & copyright notice

**Read this before making the repository public or using the data commercially.**

## What this dataset is
Factual, structured **metadata** about 55 woodworking projects shown in the third-party **WoodSense:
Craft & Identifier** app (`com.woodworkingplan.woodidentify`), operated by **Next Vision Limited**
(built on Glority's platform). Fields: titles, categories, difficulty, time, dimensions, wood types,
tool names, material/shopping item names + quantities + specs, image URLs, PDF URLs, section
availability, counts.

## What it deliberately does NOT contain
- **No step-by-step construction instructions** (the app's copyrighted guided-build prose).
- **No plan PDF contents** — only the `pdf_plan.url` (a link to the vendor's file), never the file.
- **No cut-list / parts dimensions** harvested from the UI (their only on-screen source is the
  copyrighted step flow); the one `parts` entry present is from an API response, not transcribed prose.

## Images & PDFs are links, not copies
`images[].url` and `pdf_plan.url` point to the vendor CDN (`static.woodsensepro.com`). The repo stores
**no binary assets**. Embedding or hotlinking those URLs re-uses the vendor's hosted content and is
subject to their terms.

## Licensing / redistribution
The WoodSense app Terms permit **private, non-commercial use only**; they do not grant redistribution
or derivative-works rights over the catalogue. Therefore:
- **Keep this repository private** unless you have written permission from Next Vision Limited, or have
  independently confirmed the metadata is not protected in your jurisdiction.
- Do **not** incorporate this data into a competing product without that permission.
- This dataset is provided as-is for your own analysis/record-keeping; **no license is granted here**
  for third-party redistribution.

## Provenance
Collected from an **authorized, logged-in device** via UI automation (metadata only) and the app's own
decrypted API responses (image/PDF URLs). No app modification, root, signature forgery, or private-cache
extraction. See `docs/COLLECTION_METHOD.md`.

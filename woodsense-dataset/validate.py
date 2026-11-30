#!/usr/bin/env python3
"""Validate the dataset: 55 ids, unique, schema-shaped, provenance present."""
import json, glob, sys
master=json.load(open("data/woodsense_projects.json"))["projects"]
ids=[p["id"] for p in master]
assert len(ids)==55, f"expected 55, got {len(ids)}"
assert len(set(ids))==55, "duplicate ids"
req={"id","title","difficulty","tools","materials","provenance","collection_status"}
for p in master:
    assert req<=set(p), f"{p['id']} missing {req-set(p)}"
    assert p["provenance"], f"{p['id']} no provenance"
files={p.split('/')[-1][:-5] for p in glob.glob("data/projects/*.json")}
assert files==set(ids), f"per-project files mismatch: {files ^ set(ids)}"
print(f"OK: {len(ids)} projects, unique ids, all provenance, {len(files)} per-project files")

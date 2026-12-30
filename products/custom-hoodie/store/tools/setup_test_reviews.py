"""Placeholder reviews for the preview: metaobject type cm_review (same fields as hg_review + date) in the Door Cover store.
Source: the 40 reviews on clingmates' page (placeholders only, verified=false per our rule). Delete with the test product."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gql import gql
here = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(here, "test_files.json")))
C = json.load(open(os.path.join(here, "../reference/clingmates/content.json")))
d = gql('{ metaobjectDefinitionByType(type:"cm_review"){ id } }')
if not d["metaobjectDefinitionByType"]:
    r = gql("""mutation($d:MetaobjectDefinitionCreateInput!){ metaobjectDefinitionCreate(definition:$d){ metaobjectDefinition{id} userErrors{message} } }""",
        {"d": {"type": "cm_review", "name": "Review (theme test)", "access": {"storefront": "PUBLIC_READ"},
               "fieldDefinitions": [{"key": "name", "name": "Name", "type": "single_line_text_field"}, {"key": "body", "name": "Review", "type": "multi_line_text_field"},
                                    {"key": "rating", "name": "Rating", "type": "number_integer"}, {"key": "photo", "name": "Photo", "type": "file_reference"},
                                    {"key": "verified", "name": "Verified", "type": "boolean"}, {"key": "date", "name": "Date", "type": "date"}]}})
    print(r)
M = """mutation($h:MetaobjectHandleInput!,$m:MetaobjectUpsertInput!){ metaobjectUpsert(handle:$h, metaobject:$m){ metaobject{id} userErrors{message} } }"""
for i, rv in enumerate(C["reviews"]):
    if rv["review"].strip() == "Fjfjdjfjf": continue  # test entry
    f = [{"key": "name", "value": rv["author"]}, {"key": "body", "value": rv["review"]}, {"key": "rating", "value": str(rv["rating"])},
         {"key": "verified", "value": "false"}, {"key": "date", "value": rv["date"][:10]}]
    ph = F.get(f"review-{i:02d}-0.jpg")
    if ph: f.append({"key": "photo", "value": ph["id"]})
    r = gql(M, {"h": {"type": "cm_review", "handle": f"r-{i:03d}"}, "m": {"fields": f}})["metaobjectUpsert"]
    if r["userErrors"]: print(i, r["userErrors"])
print("done", len(C["reviews"]))

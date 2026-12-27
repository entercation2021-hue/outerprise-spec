#!/usr/bin/env python3
"""Reproduce Outerprise crosswalk checks. Usage: python3 verify_crosswalk.py [manifest.json]
Fetches IETF archive TXT/XML and DataCite; prints MATCH/MISMATCH/BLOCKED/NOT_RUN. No writes."""
import json,sys,hashlib,urllib.request,urllib.error
m=json.load(open(sys.argv[1] if len(sys.argv)>1 else "frozen-input-manifest-2026-12-27.json"))
def get(u):
 req=urllib.request.Request(u,headers={"User-Agent":"outerprise-verify/1.0"})
 with urllib.request.urlopen(req,timeout=30) as r: return r.status,r.read()
ok=bad=0
for r in m["revisions"]:
 for kind in ("txt","xml"):
  url,exp=r.get(kind+"_url"),r.get(kind+"_sha256")
  if not url or not exp: print(f"NOT_RUN {r['revision']} {kind} no frozen hash"); continue
  try:
   s,b=get(url); h=hashlib.sha256(b).hexdigest(); print(("MATCH " if h==exp else "MISMATCH ")+f"{r['revision']} {kind} {len(b)} {h}"); ok+=h==exp; bad+=h!=exp
  except urllib.error.HTTPError as e: print(f"BLOCKED {r['revision']} {kind} HTTP {e.code}"); bad+=1
print(f"archive MATCH {ok} MISMATCH/BLOCKED {bad}")
try:
 s,b=get("https://api.datacite.org/dois?query=Outerprise&page%5Bsize%5D=100"); d=json.loads(b)
 dois={x["id"].lower() for x in d["data"]}; exp=set(m["zenodo_version_dois"])|set(m["zenodo_concept_dois"])
 print(f"DataCite total {d['meta']['total']} frozen {len(exp)} MATCH" if dois==exp else f"DataCite MISMATCH missing={sorted(exp-dois)} extra={sorted(dois-exp)}")
except Exception as e: print("DataCite BLOCKED",e)
print("OpenAlex DOI-by-DOI NOT_RUN if 429; ORCID education:",m["orcid_education"])

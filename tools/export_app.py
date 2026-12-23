"""Writes one JSON file per blog, plus site.json, into _app/ for the owner's control app."""
import json, pathlib, sys, yaml
R = pathlib.Path(__file__).resolve().parents[1]; O = R / "_app"; O.mkdir(exist_ok=True)
for f in O.glob("*.json"): f.unlink()
for f in sorted((R / "posts").glob("*.md")):
    _, top, body = f.read_text("utf-8").split("---\n", 2); p = yaml.safe_load(top)
    d = {"title": p["title"], "date": str(p["date"]), "topic": p["topic"], "summary": p["summary"], "question": p.get("question", ""), "paused": bool(p.get("draft")), "body": body.strip()}
    (O / f"{f.stem}.json").write_text(json.dumps(d, ensure_ascii=False), "utf-8")
S = yaml.safe_load((R / "site.yml").read_text("utf-8"))
(O / "site.json").write_text(json.dumps({"headline": S["tagline"], "intro": S["intro"], "email": S.get("email") or "", "topics": [t[0] for t in S["topics"]], "url": "https://" + S["domain"]}, ensure_ascii=False), "utf-8")
print("exported", len(list(O.glob("*.json"))))

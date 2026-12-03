#!/usr/bin/env python3
"""Checks expenses.json and recurring.json so a typo can't break the page."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MONTH = re.compile(r"^\d{4}-\d{2}$")
errors = []

def load(name):
    try:
        data = json.loads((ROOT / name).read_text())
    except Exception as e:
        errors.append(f"{name}: cannot read ({e})")
        return []
    if not isinstance(data, list):
        errors.append(f"{name}: top level must be a list")
        return []
    return data

expenses = load("expenses.json")
seen = set()
for n, e in enumerate(expenses, 1):
    where = f"expenses.json #{n}"
    if not isinstance(e, dict):
        errors.append(f"{where}: not an object"); continue
    if not e.get("id"): errors.append(f"{where}: missing id")
    elif e["id"] in seen: errors.append(f"{where}: duplicate id {e['id']}")
    else: seen.add(e["id"])
    if not DATE.match(str(e.get("date", ""))): errors.append(f"{where}: date must be YYYY-MM-DD")
    if not str(e.get("category", "")).strip(): errors.append(f"{where}: missing category")
    if e.get("url") and not re.match(r"^https?://\S+$", str(e["url"])): errors.append(f"{where}: url must start with http:// or https://")
    if not isinstance(e.get("amount"), (int, float)) or isinstance(e.get("amount"), bool) or e["amount"] < 0:
        errors.append(f"{where}: amount must be a number >= 0")

rules = load("recurring.json")
rseen = set()
for n, r in enumerate(rules, 1):
    where = f"recurring.json #{n}"
    if not isinstance(r, dict):
        errors.append(f"{where}: not an object"); continue
    if not r.get("id"): errors.append(f"{where}: missing id")
    elif r["id"] in rseen: errors.append(f"{where}: duplicate id {r['id']}")
    else: rseen.add(r["id"])
    if not str(r.get("name", "")).strip(): errors.append(f"{where}: missing name")
    if r.get("url") and not re.match(r"^https?://\S+$", str(r["url"])): errors.append(f"{where}: url must start with http:// or https://")
    if not isinstance(r.get("amount"), (int, float)) or r["amount"] < 0: errors.append(f"{where}: amount must be a number >= 0")
    if not isinstance(r.get("day"), int) or not 1 <= r["day"] <= 31: errors.append(f"{where}: day must be 1-31")
    if not MONTH.match(str(r.get("start", ""))): errors.append(f"{where}: start must be YYYY-MM")
    end = r.get("end", "")
    if end and not MONTH.match(str(end)): errors.append(f"{where}: end must be YYYY-MM or empty")
    elif end and end < r.get("start", ""): errors.append(f"{where}: end is before start")

for msg in errors:
    print("ERROR", msg)
print(f"{len(expenses)} expenses, {len(rules)} recurring rules, {len(errors)} errors")
sys.exit(1 if errors else 0)

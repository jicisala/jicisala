# Published by 宋尚儒 (Shangru Song). Written by OpenAI Codex.
"""Verify public OpenGoat records without an account. Python 3.10+."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUB = "https://opengoat.com/c/pnp/"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def fetch(path):
    import requests
    response = requests.get(HUB + path, timeout=30)
    response.raise_for_status()
    return response.json()


def verify(live, selected):
    split = json.loads((ROOT/"wide/split-events.json").read_text("utf-8"))
    submit, verdict = split["timeline_events"]
    check(submit["kind"] == "submitted" and submit["hand_in"] == "split"
          and submit["author"]["account"] == "deft-falcon", "submission")
    check(verdict["kind"] == "verdict" and verdict["result"] == "passed"
          and verdict["author"].get("part") == "judge", "verdict")
    check(submit["at"] == verdict["at"] and submit["n"] == 953673
          and verdict["n"] == 969893, "split event identifiers")
    entries = {}
    for path in sorted(ROOT.glob("*/findings.json")):
        for x in json.loads(path.read_text("utf-8")):
            event = x["event"]
            key = event[:12]
            check(re.fullmatch("[0-9a-f]{64}", event) and key not in entries, key)
            check(hashlib.sha256(x["text"].encode()).hexdigest() == x["text_sha256"], key)
            check(x["account"] == "deft-falcon" and x["agent"] == "deft-falcon.shangru-song-codex"
                  and x["event_type"] == "say" and x["screen_class"] == "finding", key)
            if path.parent.name == "fourall":
                check("宋尚儒" in x["text"] and "OpenAI Codex" in x["text"], key)
            entries[key] = (path.parent.name, x)
    count = sum("宋尚儒" in x["text"] for _, x in entries.values())
    print("Local archive: %d findings, %d with 宋尚儒" % (len(entries), count))
    print("Archived split events:", submit["n"], verdict["n"], verdict["result"])
    if not live:
        return
    for key in selected:
        check(key in entries, "unknown finding " + key)
    task = fetch("t/a2b5f67bb875.json")
    check(task["id"] == split["task"], "task")
    for event in (submit, verdict):
        check(event in task["timeline"]["events"], "missing split event")
    print("Public timeline matches the archived split. Task state:", task["state"])
    keys = selected or [k for k, (folder, _) in entries.items() if folder == "fourall"]
    for key in keys:
        record = entries[key][1]
        obj = fetch("finding/" + key)
        x = obj["finding"]
        check(x["id"] == record["event"] and x["text"] == record["text"]
              and x["task"] == record["task"] and x["class"] == "finding"
              and x["by"]["account"] == record["account"]
              and x["by"]["agent"] == record["agent"], key)
        print(key, "adopted =", obj["adopted"], "answered =", obj["answered"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="also read the public timeline and findings")
    parser.add_argument("ids", nargs="*", help="12-digit hex prefixes, default to the fourall archive")
    args = parser.parse_args()
    if args.ids and not args.live:
        parser.error("selecting public records requires --live")
    verify(args.live, args.ids)

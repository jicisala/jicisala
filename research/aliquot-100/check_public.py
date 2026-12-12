"""Optional live check against the public FactorDB RPC endpoint. Read only."""
import json
from time import sleep
from urllib.request import Request, urlopen

from verify import check, check_receipts, load


def fetch(group):
    calls = []
    for r in group:
        for key in ("cofactor_id", "term_id"):
            params = dict(target={"id": int(r[key])}, detail=1, decimal=True)
            calls.append(("get_number", params))
        params = {"start": {"expr": r["start"]}, "type": 1, "from": r["index"]}
        calls.append(("get_sequence", params))
    payload = [{"id": i, "jsonrpc": "2.0", "method": method, "params": params}
               for i, (method, params) in enumerate(calls)]
    request = Request("https://factordb.com/rpc", data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json",
                               "User-Agent": "Aliquot100-Verification/1.0"})
    with urlopen(request, timeout=60) as stream:
        replies = json.load(stream)
    by_id = {v["id"]: v["result"] for v in replies}
    check(len(by_id) == len(calls), "incomplete server reply")
    return [by_id[i] for i in range(len(calls))]


def compare(r, receipt, c, t, s):
    for reply, key, expected in ((c, "cofactor_id", "cofactor"), (t, "term_id", "value")):
        check(str(reply["id"]["fid"]) == r[key] and reply["decimal"] == r[expected],
              "different number")
        check(reply["status"] == "FF", "incomplete factorization")
        factors = reply["factors"]["factors"]
        check(any(str(f.get("fid")) == receipt["credited_fid"] and
                  f.get("credited_to") == receipt["displayed_credit"] for f in factors),
              "credit unavailable or different")
        powers = [[p, 1] for p in r["split"]]
        if key == "term_id":
            powers += r["known"]
        check(sorted(powers) == sorted([f["base"], f["exponent"]] for f in factors),
              "different factors")
    a, b = s["terms"][:2]
    check(a["index"] == r["index"] and a["value"] == r["value"], "different term")
    check(b["index"] == r["index"] + 1 and b["value"] == r["next_value"],
          "different successor")


if __name__ == "__main__":
    rows, receipts = load("records.json")["cases"], load("receipts.json")
    check_receipts(rows, receipts)
    for offset in range(0, len(rows), 6):
        group = rows[offset:offset + 6]
        if offset:
            sleep(1)
        data = fetch(group)
        for j, row in enumerate(group):
            compare(row, receipts["reports"][offset + j], *data[3*j:3*j + 3])
            print("OK  ", row["start"], row["index"], "FF, Shangru Song, successor")
    print(f"Verified {len(rows)} public records at FactorDB")

# Published by 宋尚儒 (Shangru Song). Proof and checks by OpenAI Codex.
"""Run cross.cpp and compare all search totals, Python 3.10 or later."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
EDGES = list(combinations(range(5),2))


def check(ok):
    if not ok:
        raise ArithmeticError("check failed")


def degree_check():
    cases = [[],[]]
    for mask in range(1024):
        graph = {e for j,e in enumerate(EDGES) if mask>>j & 1}
        r = [sum(v in e for e in graph)%3 for v in range(5)]
        for case in (0,1):
            if r != [0,0,0,0,case]:
                continue
            cases[case].append(graph)
            if not case and graph:
                check(len(graph)==6 and len(set().union(*graph))==4)
            elif case:
                missing = set(EDGES)-graph
                check(len(missing)==2 and set().union(*missing)==set(range(4)))
    check(list(map(len,cases))==[6,3])
    print("Pair graph check passed.")


def run(case, index, workers):
    exe = HERE/("cross.exe" if sys.platform=="win32" else "cross")
    output = subprocess.check_output([str(exe),str(case),str(index),str(workers)])
    row = list(map(int,output.split()))
    check(len(row)==16 and row[13]==0)
    return row


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--graphs-only",action="store_true")
    args = p.parse_args()
    if not 1<=args.workers<=256:
        p.error("choose from 1 to 256 workers")
    degree_check()
    if args.graphs_only:
        return
    expected = (HERE/"cross.txt").read_text("utf-8").splitlines()
    for case in range(4):
        with ThreadPoolExecutor(args.workers) as ex:
            results = list(ex.map(lambda i:run(case,i,args.workers),range(args.workers)))
        for j in (0,2):
            check(len({row[j] for row in results})==1)
        totals = [(max if j in (0,2,12) else sum)(entries)
                  for j,entries in enumerate(zip(*results))]
        print(case,totals,flush=True)
        check(totals==list(map(int,expected[case].split())))
    print("No graph and parity case has five compatible extensions.")


if __name__=="__main__":
    main()

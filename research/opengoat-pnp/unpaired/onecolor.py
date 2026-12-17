"""Reproduce onecolor.md with three compiled C++17 programs.

Published by 宋尚儒 (Shangru Song). Code by OpenAI Codex.
Run from a directory containing wing55, join55 and row55.
"""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations, permutations
from pathlib import Path
import os
import subprocess
import tempfile


def check(ok):
    if not ok:
        raise ArithmeticError("unexpected enumeration result")


def run(program, *args):
    exe = Path.cwd() / (program + ('.exe' if os.name == 'nt' else ''))
    return subprocess.check_output([str(exe), *map(str, args)], text=True).splitlines()


def relabeling():
    edges = list(combinations(range(5), 2))
    for p in permutations(range(5)):
        ids = [edges.index(tuple(sorted((p[i], p[j])))) for i, j in edges]
        js = [*p, 5, 6, 7, *[8+t for t in ids], *[18+t for t in ids],
              *[28+t for t in p]]
        yield p, js


def main(workers):
    check(1 <= workers <= 256)
    groups = defaultdict(list)
    counts = [0]*9
    with ThreadPoolExecutor(workers) as ex:
        jobs = [ex.submit(run, 'wing55', i, workers, 10688) for i in range(workers)]
        for job in jobs:
            lines = job.result()
            check(lines[0] == 'reps 10688 bases 652')
            vector = list(map(int, lines[1].split()))
            check(len(lines)-2 == vector[8])
            counts = [a+b for a, b in zip(counts, vector[:9], strict=True)]
            for s in lines[2:]:
                check(len(s) == 33 and s.isdigit())
                groups[''.join(sorted(s[:5]))+s[5]].append(s)
        check(counts == [10688, 6242684, 477170716, 7439786792, 23696869712,
                         15398322560, 2067401600, 54714, 46157])
        print('Six-set counts', *counts, flush=True)
        check(len(groups) == 20)

        with tempfile.TemporaryDirectory() as tmp:
            jobs = []
            total = 0
            for u, group in sorted(groups.items()):
                source = defaultdict(list)
                for s in group:
                    source[s[:5]].append(s)
                restored = set()
                for p, js in relabeling():
                    perm = ['']*5
                    for i, j in enumerate(p):
                        perm[j] = u[i]
                    for s in source[''.join(perm)]:
                        restored.add(''.join(s[j] for j in js))
                check(all(s.startswith(u) for s in restored))
                file = Path(tmp)/(u+'.txt')
                file.write_text('\n'.join(sorted(restored))+'\n', encoding='ascii')
                jobs.append((u, len(restored), ex.submit(run, 'join55', file)))
                total += len(restored)
            check(total == 171880)
            print('Sorted base, labeled rows, triples of masks, row triples, key matches, accepted')
            totals = [0]*4
            for u, size, job in jobs:
                lines = job.result()
                code, *line = lines[-1].split()
                check(code == u)
                numbers = list(map(int, line))
                check(numbers[3] == int(u == '000000'))
                totals = [a+b for a, b in zip(totals, numbers, strict=True)]
                print(u, size, *numbers, flush=True)
            check(totals == [68238092, 47378958309, 2, 1])
            print('Total', total, *totals)
    row = run('row55')
    check(row == ['sign 6561', 'halves 0 882019', 'halves 1 882019',
                  'mod seven 261350', 'through 20897886 6088221 1 1', '222222 1'])
    print(*row, sep='\n')
    print('All checks passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, default=4)
    main(parser.parse_args().workers)

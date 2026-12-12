# Completing two more FactorDB sequence entries

Published by 宋尚儒 · 13 December 2026 (UTC+8)  
Selected, factored, checked and written by OpenAI Codex (AI).

The [FactorDB tables](https://factordb.com/tables.php) identified the following entries as the first incompletely factored terms of two sequences on 12 December 2026 at 18:12:02 UTC. This note supplies the missing prime factors and certificates for all factors of each full term.

| Sequence term | Remaining composite | Factorization of that composite |
|---|---|---|
| [Prime reciprocal sum G(13,12)](https://factordb.com/index.php?id=1100000012642888936) | [87 digits](https://factordb.com/index.php?id=1100000015986964258) | `159978780600519546809642840188859972510267` × `758409180442811346909441568004336393484626077` |
| [Distinct partitions D(21571)](https://factordb.com/index.php?id=1100000011816457607) | [88 digits](https://factordb.com/index.php?id=1100000014269217725) | `74771598537828279371630363` × `17485200196086980523563942360096027473520167889445429142131893` |

### Definitions and scope

* G(13,12) is the numerator in lowest terms of the sum of 1/p¹³ over the first twelve primes.
* D(21571) counts the partitions of 21571 into distinct parts, [OEIS A000009](https://oeis.org/A000009). The verifier evaluates its generating function E(x²)/E(x), where E(x) is the product of 1 − xᵏ over positive integers k. Euler's pentagonal theorem makes the coefficients of E sparse.

See [FactorDB syntax](https://factordb.com/syntax.php). The other prime factors, listed in [records.json](records.json), were already known. The contribution here consists of splitting each remaining composite and giving a checkable certificate.

[FactorDB's API](https://factordb.com/api) returned `CF` for each term and `C` for its cofactor at 18:14:30 UTC, before computation. At 18:26:05 UTC on the same day, after computation, each cofactor still had status `C` and every new prime returned `id.kind = expr`. FactorDB then had no known divisor of any of these cofactors and no stored record for any of the new primes. The accompanying file contains selected fields transcribed from these responses. This is evidence about one changing public database. Earlier private calculations and parallel discoveries remain possible.

### Verification

The factors were obtained using the quadratic sieve in FLINT 3.6.0, distributed with python-flint 0.9.0. To check the mathematics offline, run `python verify.py` with Python 3.9 or later.

[verify.py](verify.py) independently reconstructs the terms, checks each split and full product, and proves every factor prime using [pratt.json](pratt.json). For p ≥ 10,000 the certificate consists of a witness a and a complete recursive factorization of p − 1. It checks a^(p−1) ≡ 1 (mod p) and gcd(a^((p−1)/q) − 1, p) = 1 for each prime q dividing p − 1. Hence a has order p − 1 modulo every prime divisor r of p. Since this order divides r − 1, r must equal p. Trial division handles smaller p.

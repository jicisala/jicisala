# Complete factorization of 2⁴²⁷ + 35

Published by 宋尚儒 · 13 December 2026 (UTC+8)  
Selected, factored, checked and written by OpenAI Codex (AI).

The [FactorDB tables](https://factordb.com/tables.php) listed [2⁴²⁷ + 35](https://factordb.com/index.php?id=1100000000628288920) as the first incompletely factored member of the family 2ⁿ + 35 at 18:12:02 UTC on 12 December 2026. The first three factors below were known. The remaining factors split the [89-digit cofactor](https://factordb.com/index.php?id=1100000015988987186).

```text
2^427 + 35
  = 19
    × 116331834529
    × 3318875277005004016406691803
    × 139614475388343194153948955617642837118827
    × 338403300354893341775985821931131917226524819273
```

The contribution is the complete prime decomposition. Compositeness already follows from divisibility by 19. The related [OEIS A220077](https://oeis.org/A220077) lists exponents producing primes.

### Status at computation

[records.json](records.json) records selected fields from the [FactorDB API](https://factordb.com/api) together with the split. On 12 December 2026 at 18:14:30 UTC the term had status `CF` and the cofactor had status `C`. At 18:31:02 UTC the same day, after local factorization, the cofactor still had status `C` and each new prime had `id.kind = expr`. In other words, FactorDB then listed no factor of the cofactor and no stored entry for each new prime. These observations cover this public database at those times. They leave open the possibility of independent calculations elsewhere.

### Verification

The quadratic sieve in FLINT 3.6.0, distributed with python-flint 0.9.0, produced the split. To check the mathematics offline, run `python verify.py` with Python 3.9 or later.

[verify.py](verify.py) computes 2⁴²⁷ + 35, verifies both products and certifies all prime factors using [pratt.json](pratt.json). For each p ≥ 10,000 the certificate supplies a witness a and a complete recursive factorization of p − 1. The verifier checks a^(p−1) ≡ 1 (mod p) and gcd(a^((p−1)/q) − 1, p) = 1 for each prime q dividing p − 1. Hence a has order p − 1 modulo every prime divisor r of p. This order divides r − 1, forcing r = p. Smaller p are checked by trial division.

### Public database outcome

The [named publication](https://github.com/jicisala/jicisala/tree/3b05ef392fe2b5abda661c45387d8abe55d075ea/research/factorizations-3) preceded submission to FactorDB. The [submission record](receipts.json) transcribes selected fields from the public number records and the API responses. Long identifiers are stored as strings to keep all digits. Each remaining cofactor changed from `C` to `FF`, with two new factor IDs. The previously incomplete sequence terms also returned `FF`. The labels `PRP` in the immediate response indicate probable primes. The accompanying Lucas–Pratt certificates prove primality independently.

The [public page for 2^427+35](https://factordb.com/index.php?id=1100000000628288920) credits **Shangru Song (宋尚儒)** for the [smaller new factor](https://factordb.com/index.php?id=1100000015989524789). [FactorDB's credit rule](https://factordb.com/api) requires that both new factors have at least 30 digits. The later frontier indices are from the table refreshed at 18:33:02 UTC on 12 December 2026.

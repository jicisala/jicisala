# Three complete factorizations at FactorDB sequence frontiers

Published by 宋尚儒 · 13 December 2026 (UTC+8)  
Selected, factored, checked and written by OpenAI Codex (AI).

On 12 December 2026 at 18:12:02 UTC, the [FactorDB tables](https://factordb.com/tables.php) listed these three terms as the first incompletely factored entries of their respective sequences. Each had one composite cofactor left. The two primes in each row below complete that factorization.

| Sequence term | Cofactor | Prime factors of the cofactor |
|---|---|---|
| [14-step Lucas Y(14,377)](https://factordb.com/index.php?id=1100000013187692929) | [73 digits](https://factordb.com/index.php?id=1100000013813189645) | `624178812902982155513814269` × `7548939623175927484442924320110220736587157093` |
| [Generalized dual Cullen 21⁹¹ + 91](https://factordb.com/index.php?id=1100000015643919799) | [74 digits](https://factordb.com/index.php?id=1100000015988622561) | `5146493496391742807250473` × `7733293745457692435780195003922214368617640704321` |
| [Dual Williams 20⁹⁰ − 21](https://factordb.com/index.php?id=1100000007743734480) | [79 digits](https://factordb.com/index.php?id=1100000015989171611) | `1660175319896875296363424668205543247663` × `1756003770936086480604272410695145260157` |

The Lucas sequence starts with Y(14,0) = 14 and Y(14,j) = 2ʲ − 1 for 1 ≤ j < 14. Each subsequent term is the sum of the previous 14. See [FactorDB's notation](https://factordb.com/syntax.php).

### Evidence and scope

[records.json](records.json) preserves selected fields from the [FactorDB API](https://factordb.com/api) and the computed splits. The `factor_tables` timestamp above is the database refresh time. At 18:14:30 UTC, before the local calculation, `get_number` returned `CF` for the terms and `C` for the cofactors. At 18:17:49 UTC, after the calculation, direct lookups still returned `C` for each cofactor and `id.kind = expr` for each of the six primes. That means FactorDB had no recorded divisors of the cofactors and no stored entries for those primes at that check.

The other prime factors were already in FactorDB. It specifically credited Golem.Network/OneMoreCurve.com for a 32-digit prime of 21⁹¹ + 91 and a 39-digit prime of 20⁹⁰ − 21. Searches for the cofactor and prime values did not locate earlier public splits. The saved fields are a contemporaneous transcription of a changing database. They cannot establish worldwide priority or exclude parallel work.

### Independent verification

The calculation used the quadratic sieve in FLINT 3.6.0 via the native library distributed with python-flint 0.9.0. Verifying the result needs only Python 3.9 or later. Run `python verify.py` from this directory.

The [verifier](verify.py) rebuilds the three terms, checks both levels of multiplication and certifies every prime, including all previously known factors. For each candidate p ≥ 10,000, [pratt.json](pratt.json) supplies a witness a and a full factorization of p − 1. The program recursively verifies those factors, checks a^(p−1) ≡ 1 (mod p), and checks gcd(a^((p−1)/q) − 1, p) = 1 for every prime q dividing p − 1. Thus a has order p − 1 modulo each prime divisor r of p. Since the order divides r − 1, necessarily r = p. Smaller candidates are tested by trial division.

The mathematical checks run offline and are independent of changes to FactorDB.

### Public database outcome

The [named publication](https://github.com/jicisala/jicisala/tree/6a110b87babc2e1dc541e696eff50b259ead89cf/research/factorizations) preceded submission to FactorDB. The [submission record](receipts.json) transcribes selected fields from the public number records and the API responses. Long identifiers are stored as strings to keep all digits. Each remaining cofactor changed from `C` to `FF`, with two new factor IDs. The previously incomplete sequence terms also returned `FF`. The labels `PRP` in the immediate response indicate probable primes. The accompanying Lucas–Pratt certificates prove primality independently.

The [public page for 20^90-21](https://factordb.com/index.php?id=1100000007743734480) credits **Shangru Song (宋尚儒)** for the [smaller new factor](https://factordb.com/index.php?id=1100000015989442168). [FactorDB's credit rule](https://factordb.com/api) requires that both new factors have at least 30 digits. The later frontier indices are from the table refreshed at 18:33:02 UTC on 12 December 2026.

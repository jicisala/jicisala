"""Check further bounds on exponents and reversals at five plus five."""
from pathlib import Path
import json

from balanced import check, dot, profiles, system


def main():
    base = Path(__file__).with_name("balanced.json")
    data = json.loads(base.read_text())
    states, columns, rhs = system(5)
    candidates = profiles()[5]
    for weights in data[1]:
        bound = 512 * min(dot(weights, col) for col in columns)
        candidates = {s for s in candidates if dot(weights, rhs + s) >= bound}
    check(len(candidates) == 391)
    extra = json.loads(base.with_name("height.json").read_text())
    for weights in extra:
        check(all(type(t) is int for t in weights))
    scale = 10**9

    def test(coefficients, weights, cutoff):
        def error(w):
            return 512 * min(dot(w, col) - scale * t
                             for t, col in zip(coefficients, columns))

        errors = [(w, error(w)) for w in weights]
        maximum = max(min(dot(w, rhs + s) - e for w, e in errors)
                      for s in candidates)
        print("upper numerator", maximum, "scale", scale, "strict bound", cutoff)
        check(0 <= maximum < cutoff * scale)

    test([int(i+j == 2 and y in (0, 8)) for i, j, x, y in states],
         extra[:1], 1)
    test([int(i+j == 2 and i != 1 and x != i and x != 1)
          for i, j, x, y in states], extra[1:2], 2)
    test([int((i+j == 3 and y in (0, 7)) or (i+j == 2 and y in (1, 7)))
          for i, j, x, y in states], extra[2:], 10)


if __name__ == "__main__":
    main()

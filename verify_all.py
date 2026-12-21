import random
from fractions import Fraction
rng = random.Random(20519)
for _ in range(5000):
    M = Fraction(rng.randint(50, 2000), 1); e = Fraction(rng.randint(50, 99), 100)
    c0 = Fraction(rng.randint(10, 60), 100); c1 = c0 + Fraction(rng.randint(1, 39), 100)
    assert M * (1 - e * c0) - M * (1 - e * c1) == M * e * (c1 - c0) > 0
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 80), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(5000, 50) - Fraction(5000, 200) == 75
print("HLTH-20519 VERIFY_ALL_PASS (5000 trials)")

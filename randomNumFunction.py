import math
import random


def Human_Delay(lo, hi):
    if hi <= lo:
        return lo

    roll = random.random()

    if roll < 0.15:
        return lo
    elif roll < 0.25:
        return hi + 1 + random.randint(1, max(1, (hi - lo) * 2))
    else:
        u1 = max(1e-10, abs(random.random()))
        u2 = max(1e-10, abs(random.random()))
        gaussian = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
        mid = (lo + hi) / 2
        sigma = (hi - lo) / 3
        result = int(round(mid + gaussian * sigma))
        return max(lo, min(hi, result))

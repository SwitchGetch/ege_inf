from fractions import Fraction
import math

def F(n):
    if n < 25:
        return 15
    steps, cur = [], n
    while cur >= 25:
        steps.append(cur)
        cur -= 7
    res = 15
    for s in reversed(steps):
        res = (s + 2) * res
    return res

val = Fraction(F(157163), 234) + Fraction(F(157149), 533)
val /= F(157142)
print(math.floor(val))
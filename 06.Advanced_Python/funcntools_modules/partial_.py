# partial() creates a new function with some arguments already fixed.

from functools import partial

def power(base,exponent):
    return base ** exponent

sq = partial(power , exponent = 2)
cube = partial(power , exponent = 3)

print(sq(5))
print(cube(5))

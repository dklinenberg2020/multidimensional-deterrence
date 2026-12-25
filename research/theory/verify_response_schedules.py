"""Check the three-actor examples and reproduce Figure 2 with the standard library.

Run from the project root with python3 research/theory/verify_response_schedules.py.
An order such as (0, 1, 0) means A and C move together, then B moves.
All matrix entries and characteristic polynomials use rational arithmetic.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt

ACTORS = range(3)
ABC = (0, 1, 2)
CBA = (2, 1, 0)
IDENTITY = tuple(tuple(int(i == j) for j in ACTORS) for i in ACTORS)


def multiply(left, right):
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in zip(*right)) for row in left)


def update(matrix, order):
    result = IDENTITY
    for phase in sorted(set(order)):
        step = tuple(matrix[i] if order[i] == phase else IDENTITY[i]
                     for i in ACTORS)
        result = multiply(step, result)
    return result


def polynomial(matrix):
    """Coefficients of the monic cubic in descending powers."""
    (a, b, c), (d, e, f), (g, h, i) = matrix
    trace = a + e + i
    minors = a * e + a * i + e * i - b * d - c * g - f * h
    determinant = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return 1, -trace, minors, -determinant


def check_schedules():
    reversal = ((0, 1, -F(1, 2)), (0, 0, 1), (1, 0, 0))
    assert polynomial(update(reversal, ABC)) == (1, F(1, 2), -1, 0)
    assert polynomial(update(reversal, CBA)) == (1, -F(1, 2), 0, 0)
    half = F(1, 2)
    matrix = ((0, half, half), (half, 0, half), (-half, -1, 0))
    # Each group below has one characteristic polynomial. The simultaneous
    # cubic factors as (z + 1/2)(z^2 - z/2 + 3/4).
    sets = [
        ([(0, 0, 0)], (1, 0, half, F(3, 8))),
        ([(0, 1, 1), (1, 0, 0)], (1, 0, F(7, 8), 0)),
        ([(0, 1, 0), (1, 0, 1)], (1, F(1, 4), F(5, 8), 0)),
        ([(0, 0, 1), (1, 1, 0), ABC, (2, 0, 1), (1, 2, 0)],
         (1, F(3, 4), F(1, 8), 0)),
        ([CBA, (0, 2, 1), (1, 0, 2)], (1, F(5, 8), F(1, 4), 0)),
    ]
    schedules = {x for x in product(ACTORS, repeat=3)
                 if set(x) == set(range(max(x) + 1))}
    tested = set()
    for orders, target in sets:
        for order in orders:
            assert order not in tested
            assert polynomial(update(matrix, order)) == target
            tested.add(order)
        # Apply the quadratic Jury test after factoring out z or z + 1/2.
        a, b = (target[1:3] if target[-1] == 0 else (-half, F(3, 4)))
        assert min(1 + a + b, 1 - a + b, 1 - b) > 0
    assert schedules == tested and len(tested) == 13
    forward = update(matrix, ABC)
    reverse = update(matrix, CBA)
    pair = multiply(reverse, forward)
    assert polynomial(pair) == (1, 1, -F(1, 8), 0)
    assert 0.5 + sqrt(6) / 4 > 1
    return forward, reverse, pair


def coordinates(two_rounds):
    """Relative Euclidean norm at even rounds, starting from (1,1,1)."""
    vector = ((1,), (1,), (1,))
    for k in range(7):
        norm = sqrt(sum(x[0] ** 2 for x in vector) / 3)
        yield f"({2*k},{norm:.7f})"
        vector = multiply(two_rounds, vector)


if __name__ == "__main__":
    forward, reverse, pair = check_schedules()
    print("Verified the order reversal, all 13 fixed schedules, and the two-round product.")
    for label, transition in [("ABC", multiply(forward, forward)),
                              ("CBA", multiply(reverse, reverse)),
                              ("Alternating", pair)]:
        print(label, *coordinates(transition))

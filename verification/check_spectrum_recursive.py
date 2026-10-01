#!/usr/bin/env python3
"""Independent recursive-tree regression for the phase-erasure spectrum.

Unlike ``check_phase_fiber.py``, this implementation constructs maps by the
root action and recursively chosen sections.  It is still a finite regression,
not a proof of the theorem.
"""

from functools import lru_cache
from itertools import product


def compose(left, right):
    return tuple(left[right[x]] for x in range(len(right)))


@lru_cache(maxsize=None)
def rooted_tree_maps(p, depth):
    """Return every depth-``depth`` rooted p-ary tree endomorphism."""
    if depth == 0:
        return ((),)
    shallower = rooted_tree_maps(p, depth - 1)
    maps = []
    for root_action in product(range(p), repeat=p):
        for sections in product(shallower, repeat=p):
            values = []
            for x in range(p**depth):
                digit = x % p
                tail = x // p
                section_value = 0 if depth == 1 else sections[digit][tail]
                values.append(root_action[digit] + p * section_value)
            maps.append(tuple(values))
    return tuple(maps)


def projection(p, r, k):
    return tuple(x % (p**k) for x in range(p**r))


def hidden_exponent(p, r, k):
    d = r - k
    return p**k * (sum(p**j for j in range(1, d + 1)) - d)


def main():
    p, r = 2, 3
    maps = rooted_tree_maps(p, r)
    assert len(maps) == 16384

    fibers = []
    previous = None
    for k in range(1, r + 1):
        erase = projection(p, r, k)
        identity_fiber = {
            mapping
            for mapping in maps
            if compose(mapping, erase) == erase
            and compose(erase, mapping) == erase
        }
        expected = p ** hidden_exponent(p, r, k)
        assert len(identity_fiber) == expected
        if previous is not None:
            assert identity_fiber < previous
        previous = identity_fiber
        fibers.append((k, len(identity_fiber)))

    assert fibers == [(1, 256), (2, 16), (3, 1)]
    print("PASS independent recursive-tree spectrum check")
    print(f"identity fibers (k, size): {tuple(fibers)}")


if __name__ == "__main__":
    main()

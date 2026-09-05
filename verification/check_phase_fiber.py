#!/usr/bin/env python3
"""Finite regression checks for AI-MATH-0001.

These exhaustive small cases test definitions and indexing. They are not a
computer proof of the general theorem.
"""


if not __debug__:
    raise RuntimeError(
        "Verification requires assertions; rerun without -O, -OO, "
        "or PYTHONOPTIMIZE."
    )

from itertools import product


def compose(left, right):
    """Return left after right."""
    return tuple(left[right[x]] for x in range(len(right)))


def identity(size):
    return tuple(range(size))


def is_compatible(mapping, p, r):
    size = p**r
    if len(mapping) != size:
        return False
    for k in range(1, r + 1):
        modulus = p**k
        for x in range(size):
            for y in range(size):
                if (x - y) % modulus == 0:
                    if (mapping[x] - mapping[y]) % modulus != 0:
                        return False
    return True


def all_compatible_maps(p, r):
    size = p**r
    return [
        mapping
        for mapping in product(range(size), repeat=size)
        if is_compatible(mapping, p, r)
    ]


def low_projection(p, r):
    return tuple(x % p for x in range(p**r))


def cyclic_return(portrait, start):
    result = identity(len(portrait[0]))
    for step in range(len(portrait)):
        result = compose(portrait[(start + step) % len(portrait)], result)
    return result


def translated(mapping, source_shift, target_shift):
    size = len(mapping)
    return tuple(
        (mapping[(x + source_shift) % size] - target_shift) % size
        for x in range(size)
    )


def canonical_translation_rotation(portrait):
    """Canonical representative under phase translations and cyclic shifts."""
    size = len(portrait[0])
    phases = len(portrait)
    candidates = []
    for rotation in range(phases):
        rotated = portrait[rotation:] + portrait[:rotation]
        for shifts in product(range(size), repeat=phases):
            changed = tuple(
                translated(rotated[i], shifts[i], shifts[(i + 1) % phases])
                for i in range(phases)
            )
            candidates.append(changed)
    return min(candidates)


def phase_sections(global_map, p, n, r, cycle):
    scale = p**n
    fiber_size = p**r
    sections = []
    for i, source in enumerate(cycle):
        target = cycle[(i + 1) % len(cycle)]
        values = []
        for t in range(fiber_size):
            value = global_map[source + scale * t]
            assert (value - target) % scale == 0
            values.append(((value - target) // scale) % fiber_size)
        sections.append(tuple(values))
    return tuple(sections)


def component_signature(mapping):
    """An isomorphism invariant sufficient to distinguish the displayed pair."""
    size = len(mapping)
    incoming = [0] * size
    for target in mapping:
        incoming[target] += 1
    queue = [x for x in range(size) if incoming[x] == 0]
    removed = set()
    while queue:
        x = queue.pop()
        removed.add(x)
        y = mapping[x]
        incoming[y] -= 1
        if incoming[y] == 0:
            queue.append(y)
    cycle_nodes = set(range(size)) - removed

    neighbors = [set() for _ in range(size)]
    for x, y in enumerate(mapping):
        neighbors[x].add(y)
        neighbors[y].add(x)

    seen = set()
    signatures = []
    for root in range(size):
        if root in seen:
            continue
        stack = [root]
        component = []
        seen.add(root)
        while stack:
            x = stack.pop()
            component.append(x)
            for y in neighbors[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        distances = []
        for x in component:
            distance = 0
            y = x
            while y not in cycle_nodes:
                y = mapping[y]
                distance += 1
            distances.append(distance)
        signatures.append(
            (len(cycle_nodes.intersection(component)), tuple(sorted(distances)))
        )
    return tuple(sorted(signatures))


def check_exact_family():
    p, r, phases = 2, 2, 4
    maps = all_compatible_maps(p, r)
    expected_all = p ** sum(p**j for j in range(1, r + 1))
    assert len(maps) == expected_all == 64

    projection = low_projection(p, r)
    stabilizer = [
        mapping
        for mapping in maps
        if compose(mapping, projection) == projection
        and compose(projection, mapping) == projection
    ]
    s_r = sum(p**j for j in range(1, r + 1))
    expected_k = p ** (s_r - p * r)
    assert len(stabilizer) == expected_k == 4

    choices = [mapping for mapping in stabilizer if mapping != projection]
    family = [tuple(prefix) + (projection,) for prefix in product(choices, repeat=3)]
    assert len(family) == (expected_k - 1) ** (phases - 1) == 27

    for portrait in family:
        assert all(len(set(edge)) > 1 for edge in portrait)
        assert all(cyclic_return(portrait, i) == projection for i in range(phases))

    orbit_representatives = {
        canonical_translation_rotation(portrait) for portrait in family
    }
    assert len(orbit_representatives) == len(family)
    return len(maps), len(stabilizer), len(family)


def check_mod8_witness():
    p, n, r = 2, 1, 2
    f = (1, 0, 3, 2, 5, 0, 7, 2)
    g = (1, 0, 3, 2, 5, 0, 3, 2)
    assert is_compatible(f, p, n + r)
    assert is_compatible(g, p, n + r)

    f_sections = phase_sections(f, p, n, r, (0, 1))
    g_sections = phase_sections(g, p, n, r, (0, 1))
    projection = low_projection(p, r)
    assert all(cyclic_return(f_sections, i) == projection for i in range(2))
    assert all(cyclic_return(g_sections, i) == projection for i in range(2))
    assert component_signature(f) != component_signature(g)
    return f_sections, g_sections


def check_reversible_witness():
    p, r = 2, 2
    ident = identity(p**r)
    involution = (0, 3, 2, 1)
    assert is_compatible(involution, p, r)
    assert compose(involution, involution) == ident
    left = (ident, ident)
    right = (involution, involution)
    assert all(cyclic_return(left, i) == ident for i in range(2))
    assert all(cyclic_return(right, i) == ident for i in range(2))
    assert canonical_translation_rotation(left) != canonical_translation_rotation(right)


def main():
    all_count, stabilizer_count, family_count = check_exact_family()
    f_sections, g_sections = check_mod8_witness()
    check_reversible_witness()
    print("PASS AI-MATH-0001 finite checks")
    print(f"compatible maps (p=2,r=2): {all_count}")
    print(f"absorbing bi-stabilizer K_E: {stabilizer_count}")
    print(f"distinct equal-return 4-phase portraits: {family_count}")
    print(f"mod-8 phase tuples: f={f_sections}, g={g_sections}")


if __name__ == "__main__":
    main()

---
title: "Built-ins: sort comparator list"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-sort"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: sort comparator list

Return *list* in sorted order. It repeatedly calls the function *comparator* with two elements. The comparator should return `true` if the first element is less than the second, and `false` otherwise. For example,

```nix
builtins.sort builtins.lessThan [ 483 249 526 147 42 77 ]
```

produces the list `[ 42 77 147 249 483 526 ]`.

This is a stable sort: it preserves the relative order of elements deemed equal by the comparator.

*comparator* must impose a strict weak ordering on the set of values in the *list*. This means that for any elements *a*, *b* and *c* from the *list*, *comparator* must satisfy the following relations:

1.  Transitivity

If a is less than b and b is less than c, then it follows that a is less than c.

```nix
comparator a b && comparator b c -> comparator a c
```

1.  Irreflexivity

```nix
comparator a a == false
```

1.  Transitivity of equivalence

First, two values a and b are considered equivalent with respect to the comparator if:

```
!comparator a b && !comparator b a
```

In other words, neither is considered "less than" the other.

Transitivity of equivalence means:

If a is equivalent to b, and b is equivalent to c, then a must also be equivalent to c.

```nix
let
  equiv = x: y: (!comparator x y && !comparator y x);
in
  equiv a b && equiv b c -> equiv a c
```

If the *comparator* violates any of these properties, then `builtins.sort` reorders elements in an unspecified manner.

Runs in `O(n log n)` time on average, where `n` is the size of the *list*. Uses an adaptive sort that exploits existing sorted runs in the input, down to `O(n)` when the list is already sorted.

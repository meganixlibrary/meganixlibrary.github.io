---
title: "Built-ins: groupBy f list"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-groupBy"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: groupBy f list

Groups elements of *list* together by the string returned from the function *f* called on each element. It returns an attribute set where each attribute value contains the elements of *list* that are mapped to the same corresponding attribute name returned by *f*.

For example,

```nix
builtins.groupBy (builtins.substring 0 1) ["foo" "bar" "baz"]
```

evaluates to

```nix
{ b = [ "bar" "baz" ]; f = [ "foo" ]; }
```

Has `O(n log n)` time complexity, where `n` is the size of the input *list*.

---
title: "Built-ins: path args"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-path"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: path args

An enrichment of the built-in path type, based on the attributes present in *args*. All are optional except `path`:

- path\
  The underlying path.

- name\
  The name of the path when added to the store. This can used to reference paths that have nix-illegal characters in their names, like `@`.

- filter\
  A function of the type expected by [`builtins.filterSource`](filtersource-e1-e2.md), with the same semantics.

- recursive\
  When `false`, when `path` is added to the store it is with a [flat hash](../../store/file-system-object/content-address.md#flat), rather than a hash of the [NAR serialization](../../store/file-system-object/content-address.md#nix-archive-nar) of the file. Thus, `path` must refer to a regular file, not a directory. This allows similar behavior to `fetchurl`. Defaults to `true`.

- sha256\
  When provided, this is the expected [content hash](../../store/file-system-object/content-address.md) of the path. Evaluation fails if the hash is incorrect, and providing a hash allows `builtins.path` to be used even when the `pure-eval` nix config option is on.

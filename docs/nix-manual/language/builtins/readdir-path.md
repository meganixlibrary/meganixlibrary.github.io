---
title: "Built-ins: readDir path"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-readDir"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: readDir path

Return the contents of the directory *path* as a set mapping directory entries to the corresponding file type. For instance, if directory `A` contains a regular file `B` and another directory `C`, then `builtins.readDir ./A` returns the set

```nix
{ B = "regular"; C = "directory"; }
```

The possible values for the file type are `"regular"`, `"directory"`, `"symlink"` and `"unknown"`.

---
title: "Valid Nix store path names"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Valid_Nix_store_path_names"
license: "MIT"
updated: "2025-06-01"
revision: 21907
categories: ["Nix"]
---

# Valid Nix store path names

All files and folders in `/nix/store` match the regular expression

```
[0-9a-z]{32}-[-.+_?=0-9a-zA-Z]+
```

- `[0-9a-f]{32}` is the hash
- `[-.+_?=0-9a-zA-Z]+` is the name

## See also

- [Nix package manager#Internals](Nix_(package_manager).md#internals)
- <https://discourse.nixos.org/t/clarification-on-package-names-and-versions/9819/8>
- function `checkName` in <https://github.com/NixOS/nix/blob/master/src/libstore/path.cc>

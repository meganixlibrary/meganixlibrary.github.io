---
title: "meta"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/meta.html"
license: "MIT"
options: 2
---

# meta

## `meta.maintainers`

List of maintainers of each module. This option should be defined at most once per module.

The option value is not a list of maintainers, but an attribute set that maps module file names to lists of maintainers.

**Type:** `list of lib.maintainers`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ lib.maintainers.alice lib.maintainers.bob ]
```

**Declared in:** [nixpkgs/lib/modules/generic/meta-maintainers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/modules/generic/meta-maintainers.nix)

## `meta.teams`

List of team maintainers of each module. This option should be defined at most once per module.

**Type:** `list of lib.teams`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ lib.teams.acme lib.teams.haskell ]
```

**Declared in:** [nixpkgs/lib/modules/generic/meta-maintainers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/modules/generic/meta-maintainers.nix)

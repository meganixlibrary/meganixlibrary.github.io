---
title: "Generic"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#modules-generic"
license: "MIT"
---

# Generic

Generic modules can be imported to extend configurations of any [class](../module-system/module-system.md#class).

## `meta-maintainers.nix`

The options below become available when using `imports = [ (nixpkgs + "/modules/generic/meta-maintainers.nix") ];`.

### `meta.maintainers`

List of maintainers of each module. This option should be defined at most once per module.

The option value is not a list of maintainers, but an attribute set that maps module file names to lists of maintainers.

*Type:* list of lib.maintainers

*Default:*

```nix
[ ]
```

*Example:*

```nix
[ lib.maintainers.alice lib.maintainers.bob ]
```

*Declared by:*

- [`nixpkgs/lib/modules/generic/meta-maintainers.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/modules/generic/meta-maintainers.nix)

### `meta.teams`

List of team maintainers of each module. This option should be defined at most once per module.

*Type:* list of lib.teams

*Default:*

```nix
[ ]
```

*Example:*

```nix
[ lib.teams.acme lib.teams.haskell ]
```

*Declared by:*

- [`nixpkgs/lib/modules/generic/meta-maintainers.nix`](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/lib/modules/generic/meta-maintainers.nix)

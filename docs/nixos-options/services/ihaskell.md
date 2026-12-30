---
title: "services.ihaskell"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ihaskell"
license: "MIT"
options: 2
---

# services.ihaskell

## `services.ihaskell.enable`

Autostart an IHaskell notebook service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/ihaskell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ihaskell.nix)

## `services.ihaskell.extraPackages`

Extra packages available to ghc when running ihaskell. The value must be a function which receives the attrset defined in `haskellPackages` as the sole argument.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
haskellPackages: []
```

**Example:**

```nix
haskellPackages: [
  haskellPackages.wreq
  haskellPackages.lens
]
```

**Declared in:** [nixos/modules/services/misc/ihaskell.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ihaskell.nix)

---
title: "services.greenclip"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.greenclip"
license: "MIT"
options: 2
---

# services.greenclip

## `services.greenclip.enable`

Whether to enable Greenclip, a clipboard manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/greenclip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/greenclip.nix)

## `services.greenclip.package`

The greenclip package to use.

**Type:** `package`

**Default:**

```nix
pkgs.haskellPackages.greenclip
```

**Declared in:** [nixos/modules/services/misc/greenclip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/greenclip.nix)

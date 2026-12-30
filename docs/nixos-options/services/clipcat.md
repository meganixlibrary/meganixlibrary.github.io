---
title: "services.clipcat"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.clipcat"
license: "MIT"
options: 2
---

# services.clipcat

## `services.clipcat.enable`

Whether to enable Clipcat clipboard daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/clipcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/clipcat.nix)

## `services.clipcat.package`

The clipcat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clipcat
```

**Declared in:** [nixos/modules/services/misc/clipcat.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/clipcat.nix)

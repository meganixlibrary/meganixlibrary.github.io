---
title: "services.spice-autorandr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.spice-autorandr"
license: "MIT"
options: 2
---

# services.spice-autorandr

## `services.spice-autorandr.enable`

Whether to enable spice-autorandr service that will automatically resize display to match SPICE client window size.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/spice-autorandr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spice-autorandr.nix)

## `services.spice-autorandr.package`

The spice-autorandr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.spice-autorandr
```

**Declared in:** [nixos/modules/services/misc/spice-autorandr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spice-autorandr.nix)

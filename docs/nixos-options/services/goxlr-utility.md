---
title: "services.goxlr-utility"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.goxlr-utility"
license: "MIT"
options: 3
---

# services.goxlr-utility

## `services.goxlr-utility.enable`

Whether to enable goxlr-utility for controlling your TC-Helicon GoXLR or GoXLR Mini

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/goxlr-utility.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/goxlr-utility.nix)

## `services.goxlr-utility.package`

The goxlr-utility package to use.

**Type:** `package`

**Default:**

```nix
pkgs.goxlr-utility
```

**Declared in:** [nixos/modules/services/audio/goxlr-utility.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/goxlr-utility.nix)

## `services.goxlr-utility.autoStart.xdg`

Start the daemon automatically using XDG autostart. Sets `xdg.autostart.enable = true` if not already enabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/goxlr-utility.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/goxlr-utility.nix)

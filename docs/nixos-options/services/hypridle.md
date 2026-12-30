---
title: "services.hypridle"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hypridle"
license: "MIT"
options: 2
---

# services.hypridle

## `services.hypridle.enable`

Whether to enable hypridle, Hyprland's idle daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/wayland/hypridle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/hypridle.nix)

## `services.hypridle.package`

The hypridle package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hypridle
```

**Declared in:** [nixos/modules/services/wayland/hypridle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/wayland/hypridle.nix)

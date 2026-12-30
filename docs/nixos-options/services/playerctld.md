---
title: "services.playerctld"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.playerctld"
license: "MIT"
options: 2
---

# services.playerctld

## `services.playerctld.enable`

Whether to enable the playerctld daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/playerctld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/playerctld.nix)

## `services.playerctld.package`

The playerctl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.playerctl
```

**Declared in:** [nixos/modules/services/desktops/playerctld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/playerctld.nix)

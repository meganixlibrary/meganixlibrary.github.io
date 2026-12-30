---
title: "services.adw-bluetooth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.adw-bluetooth"
license: "MIT"
options: 2
---

# services.adw-bluetooth

## `services.adw-bluetooth.enable`

Whether to enable Adwaita Bluetooth daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/adw-bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/adw-bluetooth.nix)

## `services.adw-bluetooth.package`

The adw-bluetooth package to use.

**Type:** `package`

**Default:**

```nix
pkgs.adw-bluetooth
```

**Declared in:** [nixos/modules/services/desktops/adw-bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/adw-bluetooth.nix)

---
title: "services.flatpak"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flatpak"
license: "MIT"
options: 2
---

# services.flatpak

## `services.flatpak.enable`

Whether to enable flatpak.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/flatpak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/flatpak.nix)

## `services.flatpak.package`

The flatpak package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flatpak
```

**Declared in:** [nixos/modules/services/desktops/flatpak.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/flatpak.nix)

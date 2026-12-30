---
title: "services.espanso"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.espanso"
license: "MIT"
options: 3
---

# services.espanso

## `services.espanso.enable`

Whether to enable Espanso.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/espanso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/espanso.nix)

## `services.espanso.package`

The espanso package to use.

**Type:** `package`

**Default:**

```nix
pkgs.espanso
```

**Example:**

```nix
pkgs.espanso-wayland
```

**Declared in:** [nixos/modules/services/desktops/espanso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/espanso.nix)

## `services.espanso.extraPackages`

Extra packages to be added to Espanso service path.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ bash curl python3 ];
```

**Declared in:** [nixos/modules/services/desktops/espanso.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/espanso.nix)

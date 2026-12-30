---
title: "programs.ironbar"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.ironbar"
license: "MIT"
options: 3
---

# programs.ironbar

## `programs.ironbar.enable`

Whether to enable ironbar, a customizable gtk-layer-shell wlroots/sway bar written in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/ironbar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/ironbar.nix)

## `programs.ironbar.package`

The ironbar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ironbar
```

**Declared in:** [nixos/modules/programs/wayland/ironbar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/ironbar.nix)

## `programs.ironbar.systemd.target`

The systemd target that will automatically start the Ironbar service.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Declared in:** [nixos/modules/programs/wayland/ironbar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/ironbar.nix)

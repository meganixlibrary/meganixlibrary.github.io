---
title: "programs.noctalia"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.noctalia"
license: "MIT"
options: 5
---

# programs.noctalia

## `programs.noctalia.enable`

Whether to enable noctalia, a sleek and customizable desktop shell for Wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/noctalia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/noctalia.nix)

## `programs.noctalia.package`

The noctalia package to use.

**Type:** `package`

**Default:**

```nix
pkgs.noctalia
```

**Declared in:** [nixos/modules/programs/wayland/noctalia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/noctalia.nix)

## `programs.noctalia.recommendedServices.enable`

Whether to enable the services used by noctalia's integrations, namely NetworkManager, bluetooth, UPower and a power profile daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/noctalia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/noctalia.nix)

## `programs.noctalia.systemd.enable`

Whether to enable a systemd user service for noctalia.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/noctalia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/noctalia.nix)

## `programs.noctalia.systemd.target`

The systemd user target that will automatically start the noctalia service.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Example:**

```nix
"hyprland-session.target"
```

**Declared in:** [nixos/modules/programs/wayland/noctalia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/noctalia.nix)

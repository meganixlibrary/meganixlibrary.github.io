---
title: "services.kanshi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kanshi"
license: "MIT"
options: 3
---

# services.kanshi

## `services.kanshi.enable`

Whether to enable kanshi, a Wayland daemon that automatically configures outputs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/kanshi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/kanshi.nix)

## `services.kanshi.package`

The kanshi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kanshi
```

**Declared in:** [nixos/modules/programs/wayland/kanshi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/kanshi.nix)

## `services.kanshi.systemd.target`

The systemd target that will automatically start the Kanshi service.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Declared in:** [nixos/modules/programs/wayland/kanshi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/kanshi.nix)

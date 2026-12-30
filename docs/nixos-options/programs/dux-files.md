---
title: "programs.dux-files"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dux-files"
license: "MIT"
options: 6
---

# programs.dux-files

## `programs.dux-files.enable`

Whether to enable Dux Files, a standalone file manager for Wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-files.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-files.nix)

## `programs.dux-files.package`

The dux-files package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dux-files
```

**Declared in:** [nixos/modules/programs/dux-files.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-files.nix)

## `programs.dux-files.portal.enable`

Whether to enable XDG desktop portals and register the Dux Files file-chooser backend.

Select Dux Files for open and save dialogs with:

```nix
xdg.portal.config.common."org.freedesktop.impl.portal.FileChooser" = [ "dfiles" ];
```

Use the configuration for your desktop instead of `common` if your desktop provides its own portal configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-files.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-files.nix)

## `programs.dux-files.systemd.enable`

Whether to enable starting Dux Files with the graphical session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-files.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-files.nix)

## `programs.dux-files.systemd.restartIfChanged`

Whether to restart the Dux Files user service when its package or configuration changes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-files.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-files.nix)

## `programs.dux-files.systemd.target`

The systemd user target that starts Dux Files.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Example:**

```nix
"wayland-session.target"
```

**Declared in:** [nixos/modules/programs/dux-files.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-files.nix)

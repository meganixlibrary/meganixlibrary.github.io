---
title: "programs.dux-calendar"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.dux-calendar"
license: "MIT"
options: 6
---

# programs.dux-calendar

## `programs.dux-calendar.enable`

Whether to enable Dux Calendar, a standalone calendar application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-calendar.nix)

## `programs.dux-calendar.package`

The dux-calendar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dux-calendar
```

**Declared in:** [nixos/modules/programs/dux-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-calendar.nix)

## `programs.dux-calendar.quickshell.package`

The quickshell package to use. The Quickshell package used to run the calendar interface.

**Type:** `package`

**Default:**

```nix
pkgs.quickshell
```

**Declared in:** [nixos/modules/programs/dux-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-calendar.nix)

## `programs.dux-calendar.systemd.enable`

Whether to enable starting Dux Calendar with the graphical session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-calendar.nix)

## `programs.dux-calendar.systemd.restartIfChanged`

Whether to restart the Dux Calendar user service when its package or configuration changes.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/dux-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-calendar.nix)

## `programs.dux-calendar.systemd.target`

The systemd user target that starts Dux Calendar.

**Type:** `string`

**Default:**

```nix
"graphical-session.target"
```

**Example:**

```nix
"wayland-session.target"
```

**Declared in:** [nixos/modules/programs/dux-calendar.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/dux-calendar.nix)

---
title: "programs.xtool"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.xtool"
license: "MIT"
options: 4
---

# programs.xtool

## `programs.xtool.enable`

Whether to enable xtool, with usbmuxd for access to iOS devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xtool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xtool.nix)

## `programs.xtool.package`

The xtool package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xtool
```

**Declared in:** [nixos/modules/programs/xtool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xtool.nix)

## `programs.xtool.sdk.enable`

Whether to enable the Darwin SDK built from Xcode, linked into each user's `~/.swiftpm`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xtool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xtool.nix)

## `programs.xtool.sdk.package`

The Darwin SDK to link, built by the same xtool as [`programs.xtool.package`](#programsxtoolpackage). Xcode must be added to the Nix store manually.

**Type:** `package`

**Default:**

```nix
config.programs.xtool.package.sdk
```

**Declared in:** [nixos/modules/programs/xtool.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xtool.nix)

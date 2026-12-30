---
title: "programs.appimage"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.appimage"
license: "MIT"
options: 3
---

# programs.appimage

## `programs.appimage.enable`

Whether to enable appimage-run wrapper script for executing appimages on NixOS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/appimage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/appimage.nix)

## `programs.appimage.package`

The appimage-run package to use.

**Type:** `package`

**Default:**

```nix
pkgs.appimage-run
```

**Example:**

```nix
pkgs.appimage-run.override {
  extraPkgs = pkgs: [ pkgs.ffmpeg pkgs.imagemagick ];
}
```

**Declared in:** [nixos/modules/programs/appimage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/appimage.nix)

## `programs.appimage.binfmt`

Whether to enable binfmt registration to run appimages via appimage-run seamlessly.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/appimage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/appimage.nix)

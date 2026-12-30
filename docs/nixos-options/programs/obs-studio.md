---
title: "programs.obs-studio"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.obs-studio"
license: "MIT"
options: 4
---

# programs.obs-studio

## `programs.obs-studio.enable`

Whether to enable Free and open source software for video recording and live streaming.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/obs-studio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/obs-studio.nix)

## `programs.obs-studio.enableVirtualCamera`

Installs and sets up the v4l2loopback kernel module, necessary for OBS to start a virtual camera.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/obs-studio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/obs-studio.nix)

## `programs.obs-studio.package`

The obs-studio package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.obs-studio
```

**Example:**

```nix
obs-studio
```

**Declared in:** [nixos/modules/programs/obs-studio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/obs-studio.nix)

## `programs.obs-studio.plugins`

Optional OBS plugins.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.obs-studio-plugins.wlrobs ]
```

**Declared in:** [nixos/modules/programs/obs-studio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/obs-studio.nix)

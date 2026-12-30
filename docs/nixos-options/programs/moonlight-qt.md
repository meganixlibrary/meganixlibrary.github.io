---
title: "programs.moonlight-qt"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.moonlight-qt"
license: "MIT"
options: 3
---

# programs.moonlight-qt

## `programs.moonlight-qt.enable`

Whether to enable Moonlight Qt, a client for playing your PC games on almost any device.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/moonlight-qt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/moonlight-qt.nix)

## `programs.moonlight-qt.package`

The moonlight-qt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.moonlight-qt
```

**Declared in:** [nixos/modules/programs/moonlight-qt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/moonlight-qt.nix)

## `programs.moonlight-qt.capSysNice`

Add the CAP_SYS_NICE capability to Moonlight Qt so that it may raise its scheduling priority.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/moonlight-qt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/moonlight-qt.nix)

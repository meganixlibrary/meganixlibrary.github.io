---
title: "programs.ccache"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.ccache"
license: "MIT"
options: 6
---

# programs.ccache

## `programs.ccache.enable`

Whether to enable CCache, a compiler cache for fast recompilation of C/C++ code.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/ccache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ccache.nix)

## `programs.ccache.packageNames`

Nix top-level packages to be compiled using CCache

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "wxwidgets_3_2"
  "ffmpeg"
  "libav_all"
]
```

**Declared in:** [nixos/modules/programs/ccache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ccache.nix)

## `programs.ccache.cacheDir`

CCache directory

**Type:** `absolute path`

**Default:**

```nix
"/var/cache/ccache"
```

**Declared in:** [nixos/modules/programs/ccache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ccache.nix)

## `programs.ccache.group`

Group owner of CCache directory

**Type:** `string`

**Default:**

```nix
"nixbld"
```

**Declared in:** [nixos/modules/programs/ccache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ccache.nix)

## `programs.ccache.owner`

Owner of CCache directory

**Type:** `string`

**Default:**

```nix
"root"
```

**Declared in:** [nixos/modules/programs/ccache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ccache.nix)

## `programs.ccache.trace`

Trace ccache usage to see which derivations use ccache

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/ccache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ccache.nix)

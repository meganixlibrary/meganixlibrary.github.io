---
title: "programs.fuse"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.fuse"
license: "MIT"
options: 3
---

# programs.fuse

## `programs.fuse.enable`

Whether to enable fuse.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/fuse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fuse.nix)

## `programs.fuse.mountMax`

Set the maximum number of FUSE mounts allowed to non-root users.

**Type:** `integer between 0 and 32767 (both inclusive)`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/programs/fuse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fuse.nix)

## `programs.fuse.userAllowOther`

Allow non-root users to specify the allow_other or allow_root mount options, see mount.fuse3(8).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/fuse.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/fuse.nix)

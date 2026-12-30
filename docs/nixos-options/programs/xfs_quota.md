---
title: "programs.xfs_quota"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.xfs_quota"
license: "MIT"
options: 6
---

# programs.xfs_quota

## `programs.xfs_quota.projects`

Setup of xfs_quota projects. Make sure the filesystem is mounted with the pquota option.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  projname = {
    id = 50;
    path = "/xfsprojects/projname";
    sizeHardLimit = "50g";
  };
}
```

**Declared in:** [nixos/modules/programs/xfs_quota.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xfs_quota.nix)

## `programs.xfs_quota.projects.<name>.fileSystem`

XFS filesystem hosting the xfs_quota project.

**Type:** `string`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/programs/xfs_quota.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xfs_quota.nix)

## `programs.xfs_quota.projects.<name>.id`

Project ID.

**Type:** `signed integer`

**Declared in:** [nixos/modules/programs/xfs_quota.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xfs_quota.nix)

## `programs.xfs_quota.projects.<name>.path`

Project directory.

**Type:** `string`

**Declared in:** [nixos/modules/programs/xfs_quota.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xfs_quota.nix)

## `programs.xfs_quota.projects.<name>.sizeHardLimit`

Hard limit of the project size.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"50g"
```

**Declared in:** [nixos/modules/programs/xfs_quota.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xfs_quota.nix)

## `programs.xfs_quota.projects.<name>.sizeSoftLimit`

Soft limit of the project size

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"30g"
```

**Declared in:** [nixos/modules/programs/xfs_quota.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xfs_quota.nix)

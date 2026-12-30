---
title: "security.isolate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.isolate"
license: "MIT"
options: 10
---

# security.isolate

## `security.isolate.enable`

Whether to enable Sandbox for securely executing untrusted programs .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.package`

The isolate-unwrapped package to use.

**Type:** `package`

**Default:**

```nix
pkgs.isolate-unwrapped
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.boxRoot`

All sandboxes are created under this directory. To avoid symlink attacks, this directory and all its ancestors must be writeable only by root.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/isolate/boxes"
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.cgRoot`

Control group which subgroups are placed under. Either an explicit path to a subdirectory in cgroupfs, or "auto:file" to read the path from "file", where it is put by `isolate-cg-helper`.

**Type:** `string`

**Default:**

```nix
"auto:/run/isolate/cgroup"
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.extraConfig`

Extra configuration to append to the configuration file.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.firstGid`

Start of block of GIDs reserved for sandboxes.

**Type:** `integer between 1000 and 65533 (both inclusive)`

**Default:**

```nix
60000
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.firstUid`

Start of block of UIDs reserved for sandboxes.

**Type:** `integer between 1000 and 65533 (both inclusive)`

**Default:**

```nix
60000
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.lockRoot`

Directory where lock files are created.

**Type:** `absolute path`

**Default:**

```nix
"/run/isolate/locks"
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.numBoxes`

Number of UIDs and GIDs to reserve, starting from `firstUid` and `firstGid`.

**Type:** `integer between 1000 and 65533 (both inclusive)`

**Default:**

```nix
1000
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

## `security.isolate.restrictedInit`

If true, only root can create sandboxes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/isolate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/isolate.nix)

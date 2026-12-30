---
title: "programs.schroot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.schroot"
license: "MIT"
options: 7
---

# programs.schroot

## `programs.schroot.enable`

Whether to enable schroot, a lightweight virtualisation tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/schroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/schroot.nix)

## `programs.schroot.package`

The schroot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.schroot
```

**Declared in:** [nixos/modules/programs/schroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/schroot.nix)

## `programs.schroot.profiles`

Custom configuration profiles for schroot.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/schroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/schroot.nix)

## `programs.schroot.profiles.<name>.copyfiles`

A list of files to copy into the chroot from the host system.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/etc/resolv.conf"
]
```

**Declared in:** [nixos/modules/programs/schroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/schroot.nix)

## `programs.schroot.profiles.<name>.fstab`

A file in the format described in [`fstab(5)`](https://man.archlinux.org/man/fstab.5), used to mount filesystems inside the chroot. The mount location is relative to the root of the chroot.

**Type:** `absolute path`

**Example:**

```nix
pkgs.writeText "my-schroot-fstab" ''
  /proc           /proc           none    rw,bind         0       0
  /sys            /sys            none    rw,bind         0       0
  /dev            /dev            none    rw,bind         0       0
  /dev/pts        /dev/pts        none    rw,bind         0       0
  /home           /home           none    rw,rbind        0       0
  /tmp            /tmp            none    rw,bind         0       0
  /dev/shm        /dev/shm        none    rw,bind         0       0
  /nix            /nix            none    ro,bind         0       0
  /run/current-system /run/current-system none rw,bind    0       0
  /run/wrappers   /run/wrappers   none    rw,bind         0       0
''
```

**Declared in:** [nixos/modules/programs/schroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/schroot.nix)

## `programs.schroot.profiles.<name>.nssdatabases`

System databases (as described in /etc/nsswitch.conf on GNU/Linux systems) to copy into the chroot from the host.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "passwd"
  "shadow"
  "group"
  "gshadow"
  "services"
  "protocols"
  "networks"
  "hosts"
]
```

**Declared in:** [nixos/modules/programs/schroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/schroot.nix)

## `programs.schroot.settings`

Schroot configuration settings. For more details, see `schroot.conf(5)`.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  noble = {
    description = "Ubuntu 24.04 Noble";
    directory = "/srv/chroot/noble";
    personality = "linux";
    preserve-environment = false;
    profile = "my-profile";
    root-users = "my-user";
    shell = "/bin/bash";
    type = "directory";
    users = "my-user";
  };
}
```

**Declared in:** [nixos/modules/programs/schroot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/schroot.nix)

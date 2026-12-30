---
title: "services.lvm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lvm"
license: "MIT"
options: 5
---

# services.lvm

## `services.lvm.enable`

Whether to enable lvm2.

> **Note:** The lvm2 package contains device-mapper udev rules and without those tools like cryptsetup do not fully function!

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/lvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/lvm.nix)

## `services.lvm.boot.thin.enable`

Whether to enable support for booting from ThinLVs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/lvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/lvm.nix)

## `services.lvm.boot.vdo.enable`

Whether to enable support for booting from VDOLVs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/lvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/lvm.nix)

## `services.lvm.dmeventd.enable`

Whether to enable the LVM dmevent daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/lvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/lvm.nix)

## `services.lvm.resizeHelper.enable`

Whether to enable lvresize_fs_helper.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/lvm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/lvm.nix)

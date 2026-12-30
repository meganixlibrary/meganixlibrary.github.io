---
title: "boot.modprobeConfig"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.modprobeConfig"
license: "MIT"
options: 2
---

# boot.modprobeConfig

## `boot.modprobeConfig.enable`

Whether to enable modprobe config. This is useful for systems like containers which do not require a kernel.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/modprobe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/modprobe.nix)

## `boot.modprobeConfig.useUbuntuModuleBlacklist`

Whether to enable Ubuntu distro's module blacklist.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/modprobe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/modprobe.nix)

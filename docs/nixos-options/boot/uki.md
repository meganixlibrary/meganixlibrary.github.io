---
title: "boot.uki"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.uki"
license: "MIT"
options: 5
---

# boot.uki

## `boot.uki.configFile`

The configuration file passed to `ukify(1)` to create the UKI.

By default this configuration file is created from [`boot.uki.settings`](#bootukisettings).

**Type:** `absolute path`

**Declared in:** [nixos/modules/system/boot/uki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uki.nix)

## `boot.uki.name`

Name of the UKI

**Type:** `string`

**Declared in:** [nixos/modules/system/boot/uki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uki.nix)

## `boot.uki.settings`

The configuration settings for ukify. These control what the UKI contains and how it is built.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/uki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uki.nix)

## `boot.uki.tries`

Number of boot attempts before this UKI is considered bad.

If no tries are specified (the default) automatic boot assessment remains inactive.

See documentation on [Automatic Boot Assessment](https://systemd.io/AUTOMATIC_BOOT_ASSESSMENT/) and [boot counting](https://uapi-group.org/specifications/specs/boot_loader_specification/#boot-counting) for more information.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/uki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uki.nix)

## `boot.uki.version`

Version of the image or generation the UKI belongs to

**Type:** `null or string`

**Default:**

```nix
config.system.image.version
```

**Declared in:** [nixos/modules/system/boot/uki.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/uki.nix)

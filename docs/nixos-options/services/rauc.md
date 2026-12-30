---
title: "services.rauc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rauc"
license: "MIT"
options: 14
---

# services.rauc

## `services.rauc.enable`

Whether to enable RAUC A/B update service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.package`

The rauc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rauc
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.bootloader`

The bootloader backend for RAUC.

**Type:** `one of "barebox", "grub", "uboot", "efi", "custom", "noop"`

**Example:**

```nix
"grub"
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.bundleFormats`

Allowable formats for the RAUC bundle.

**Type:** `list of string`

**Default:**

```nix
[
  "-plain"
  "+verity"
]
```

**Example:**

```nix
[
  "-plain"
  "+verity"
]
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.client.enable`

Whether to enable RAUC client in the system environment.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.compatible`

The compatibility string for this system. Can be any format so long as you are consistent.

**Type:** `string`

**Example:**

```nix
"nix/appliance/foo"
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.dataDir`

The state directory for RAUC.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/rauc"
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.mark-good.enable`

Whether to enable RAUC Good-marking service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.settings`

Rauc configuration that will be converted to INI. Refer to: <https://rauc.readthedocs.io/en/latest/reference.html#sec-ref-slot-config> for details on supported values.

All module-specific options override these.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.slots`

RAUC slot definitions. Every key is a slot class and every value is a list of slot indexes.

**Type:** `attribute set of list of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.slots.<name>.*.enable`

Whether to enable this RAUC slot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.slots.<name>.*.device`

The device to update.

**Type:** `string`

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.slots.<name>.*.settings`

Settings for this slot.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

## `services.rauc.slots.<name>.*.type`

The type of the device.

**Type:** `one of "raw", "nand", "nor", "ubivol", "ubifs", "ext4", "vfat"`

**Default:**

```nix
"raw"
```

**Declared in:** [nixos/modules/services/hardware/rauc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/rauc.nix)

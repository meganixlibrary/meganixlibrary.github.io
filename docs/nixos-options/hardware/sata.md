---
title: "hardware.sata"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.sata"
license: "MIT"
options: 5
---

# hardware.sata

## `hardware.sata.timeout.enable`

Whether to enable SATA drive timeouts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/sata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sata.nix)

## `hardware.sata.timeout.deciSeconds`

Set SCT Error Recovery Control timeout in deciseconds for use in RAID configurations.

Values are as follows: 0 = disable SCT ERT 70 = default in consumer drives (7 seconds)

Maximum is disk dependant but probably 60 seconds.

**Type:** `signed integer`

**Example:**

```nix
70
```

**Declared in:** [nixos/modules/hardware/sata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sata.nix)

## `hardware.sata.timeout.drives`

List of drives for which to configure the timeout.

**Type:** `list of (submodule)`

**Declared in:** [nixos/modules/hardware/sata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sata.nix)

## `hardware.sata.timeout.drives.*.idBy`

The method to identify the drive.

**Type:** `one of "path", "wwn"`

**Default:**

```nix
"path"
```

**Declared in:** [nixos/modules/hardware/sata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sata.nix)

## `hardware.sata.timeout.drives.*.name`

Drive name without the full path.

**Type:** `string`

**Declared in:** [nixos/modules/hardware/sata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/sata.nix)

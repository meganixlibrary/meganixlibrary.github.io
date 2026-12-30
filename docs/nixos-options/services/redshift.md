---
title: "services.redshift"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.redshift"
license: "MIT"
options: 8
---

# services.redshift

## `services.redshift.enable`

Enable Redshift to change your screen's colour temperature depending on the time of day.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

## `services.redshift.package`

The redshift package to use.

**Type:** `package`

**Default:**

```nix
pkgs.redshift
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

## `services.redshift.brightness.day`

Screen brightness to apply during the day, between `0.1` and `1.0`.

**Type:** `string`

**Default:**

```nix
"1"
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

## `services.redshift.brightness.night`

Screen brightness to apply during the night, between `0.1` and `1.0`.

**Type:** `string`

**Default:**

```nix
"1"
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

## `services.redshift.executable`

Redshift executable to use within the package.

**Type:** `string`

**Default:**

```nix
"/bin/redshift"
```

**Example:**

```nix
"/bin/redshift-gtk"
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

## `services.redshift.extraOptions`

Additional command-line arguments to pass to `redshift`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-v"
  "-m randr"
]
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

## `services.redshift.temperature.day`

Colour temperature to use during the day, between `1000` and `25000` K.

**Type:** `integer between 1000 and 25000 (both inclusive)`

**Default:**

```nix
6500
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

## `services.redshift.temperature.night`

Colour temperature to use at night, between `1000` and `25000` K.

**Type:** `integer between 1000 and 25000 (both inclusive)`

**Default:**

```nix
4500
```

**Declared in:** [nixos/modules/services/x11/redshift.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/redshift.nix)

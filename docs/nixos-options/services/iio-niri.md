---
title: "services.iio-niri"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.iio-niri"
license: "MIT"
options: 4
---

# services.iio-niri

## `services.iio-niri.enable`

Whether to enable IIO-Niri.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/iio-niri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/iio-niri.nix)

## `services.iio-niri.package`

The iio-niri package to use.

**Type:** `package`

**Default:**

```nix
pkgs.iio-niri
```

**Declared in:** [nixos/modules/services/misc/iio-niri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/iio-niri.nix)

## `services.iio-niri.extraArgs`

Extra arguments to pass to `iio-niri listen`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/iio-niri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/iio-niri.nix)

## `services.iio-niri.niriUnit`

The Niri **user** service unit to bind IIO-Niri's **user** service unit to.

**Type:** `non-empty string`

**Default:**

```nix
"niri.service"
```

**Declared in:** [nixos/modules/services/misc/iio-niri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/iio-niri.nix)

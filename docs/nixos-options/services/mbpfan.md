---
title: "services.mbpfan"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mbpfan"
license: "MIT"
options: 9
---

# services.mbpfan

## `services.mbpfan.enable`

Whether to enable mbpfan, fan controller daemon for Apple Macs and MacBooks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.package`

The mbpfan package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mbpfan
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.aggressive`

If true, favors higher default fan speeds.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.settings`

INI configuration for Mbpfan.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.settings.general.high_temp`

If temperature is above this, fan speed will gradually increase.

**Type:** `signed integer`

**Default:**

```nix
58
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.settings.general.low_temp`

If temperature is below this, fans will run at minimum speed.

**Type:** `signed integer`

**Default:**

```nix
55
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.settings.general.max_temp`

If temperature is above this, fans will run at maximum speed.

**Type:** `signed integer`

**Default:**

```nix
78
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.settings.general.polling_interval`

The polling interval.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

## `services.mbpfan.verbose`

If true, sets the log level to verbose.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/mbpfan.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mbpfan.nix)

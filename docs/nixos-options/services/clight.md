---
title: "services.clight"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.clight"
license: "MIT"
options: 4
---

# services.clight

## `services.clight.enable`

Whether to enable clight.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/x11/clight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/clight.nix)

## `services.clight.settings`

Additional configuration to extend clight.conf. See <https://github.com/FedeDP/Clight/blob/master/Extra/clight.conf> for a sample configuration file.

**Type:** `attribute set of (null or signed integer or string or boolean or floating point number or list of (signed integer or string or boolean or floating point number) or attribute set of (signed integer or string or boolean or floating point number or list of (signed integer or string or boolean or floating point number)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ac_capture_timeouts = [
    120
    300
    60
  ];
  captures = 20;
  gamma_long_transition = true;
}
```

**Declared in:** [nixos/modules/services/x11/clight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/clight.nix)

## `services.clight.temperature.day`

Colour temperature to use during the day, between `1000` and `25000` K.

**Type:** `signed integer`

**Default:**

```nix
5500
```

**Declared in:** [nixos/modules/services/x11/clight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/clight.nix)

## `services.clight.temperature.night`

Colour temperature to use at night, between `1000` and `25000` K.

**Type:** `signed integer`

**Default:**

```nix
3700
```

**Declared in:** [nixos/modules/services/x11/clight.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/clight.nix)

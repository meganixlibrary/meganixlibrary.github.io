---
title: "services.flap-alerted"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flap-alerted"
license: "MIT"
options: 8
---

# services.flap-alerted

## `services.flap-alerted.enable`

Whether to enable FlapAlerted.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

## `services.flap-alerted.package`

The flap-alerted package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flap-alerted
```

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

## `services.flap-alerted.environmentFiles`

Files to load environment variables from. This is useful to avoid putting secrets into the nix store. See <https://github.com/Kioubit/FlapAlerted> for a list of options.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/flap-alerted.env"
]
```

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

## `services.flap-alerted.extraArgs`

Extra command line arguments to pass to FlapAlerted. See <https://github.com/Kioubit/FlapAlerted> for a list of options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

## `services.flap-alerted.settings`

Configuration of FlapAlerted. See <https://github.com/Kioubit/FlapAlerted> for a list of options.

**Type:** `open submodule of attribute set of (null or string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

## `services.flap-alerted.settings.asn`

Your ASN number

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

## `services.flap-alerted.settings.bgpListenAddress`

Address to listen on for incoming BGP connections

**Type:** `string`

**Default:**

```nix
":1790"
```

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

## `services.flap-alerted.settings.debug`

Enable debug mode (produces a lot of output)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/flap-alerted.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/flap-alerted.nix)

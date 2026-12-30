---
title: "services.evcc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.evcc"
license: "MIT"
options: 5
---

# services.evcc

## `services.evcc.enable`

Whether to enable EVCC, the extensible EV Charge Controller and Home Energy Management System.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/evcc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/evcc.nix)

## `services.evcc.package`

The evcc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.evcc
```

**Declared in:** [nixos/modules/services/home-automation/evcc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/evcc.nix)

## `services.evcc.environmentFile`

File with environment variables to pass into the runtime environment.

Useful to pass secrets into the configuration, that get applied using `envsubst`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/evcc"
```

**Declared in:** [nixos/modules/services/home-automation/evcc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/evcc.nix)

## `services.evcc.extraArgs`

Extra arguments to pass to the `evcc` executable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/evcc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/evcc.nix)

## `services.evcc.settings`

evcc configuration as a Nix attribute set. Supports substitution of secrets using `envsubst` from the `environmentFile`.

Check for possible options in the sample [evcc.dist.yaml](https://github.com/andig/evcc/blob/0.319.1/evcc.dist.yaml).

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/home-automation/evcc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/evcc.nix)

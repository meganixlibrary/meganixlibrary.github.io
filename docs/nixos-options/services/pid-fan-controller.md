---
title: "services.pid-fan-controller"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pid-fan-controller"
license: "MIT"
options: 3
---

# services.pid-fan-controller

## `services.pid-fan-controller.enable`

Whether to enable the PID fan controller, which controls the configured fans by running a closed-loop PID control loop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/pid-fan-controller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pid-fan-controller.nix)

## `services.pid-fan-controller.package`

The pid-fan-controller package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pid-fan-controller
```

**Declared in:** [nixos/modules/services/hardware/pid-fan-controller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pid-fan-controller.nix)

## `services.pid-fan-controller.settings`

Configuration for pid-fan-controller, see <https://github.com/zimward/pid-fan-controller> for supported values.

**Type:** `open submodule of (JSON value or list of (JSON value))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/pid-fan-controller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pid-fan-controller.nix)

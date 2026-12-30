---
title: "services.logiops"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.logiops"
license: "MIT"
options: 3
---

# services.logiops

## `services.logiops.enable`

Whether to enable LogiOps, a unofficial userspace driver for HID++ Logitech devices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/logiops.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/logiops.nix)

## `services.logiops.package`

The logiops package to use.

**Type:** `package`

**Default:**

```nix
pkgs.logiops
```

**Declared in:** [nixos/modules/services/hardware/logiops.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/logiops.nix)

## `services.logiops.config`

The standard libconfig-style config for LogiOps.

**Type:** `attribute set of (libconfig value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
devices = [
{
    name = "Wireless Mouse MX Master";
    dpi = 1000;
    smartshift =
    {
        on = true;
        threshold = 30;
        torque = 50;
    };
}
];
```

**Declared in:** [nixos/modules/services/hardware/logiops.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/logiops.nix)

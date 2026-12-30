---
title: "services.ddccontrol"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ddccontrol"
license: "MIT"
options: 2
---

# services.ddccontrol

## `services.ddccontrol.enable`

Whether to enable ddccontrol for controlling displays.

This [enables `hardware.i2c`](../hardware/i2c.md#hardwarei2cenable), so note to add yourself to [`hardware.i2c.group`](../hardware/i2c.md#hardwarei2cgroup). .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/ddccontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/ddccontrol.nix)

## `services.ddccontrol.package`

The package with which to control brightness; added also to [services.dbus.packages](dbus.md#servicesdbuspackages). package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ddccontrol
```

**Example:**

```nix
pkgs.ddcutil-service
```

**Declared in:** [nixos/modules/services/hardware/ddccontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/ddccontrol.nix)

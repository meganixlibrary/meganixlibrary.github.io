---
title: "hardware.bluetooth"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.bluetooth"
license: "MIT"
options: 8
---

# hardware.bluetooth

## `hardware.bluetooth.enable`

Whether to enable support for Bluetooth.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

## `hardware.bluetooth.package`

The bluez package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bluez
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

## `hardware.bluetooth.disabledPlugins`

Built-in plugins to disable

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

## `hardware.bluetooth.hsphfpd.enable`

Whether to enable support for hsphfpd\[-prototype\] implementation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

## `hardware.bluetooth.input`

Set configuration for the input service (/etc/bluetooth/input.conf). See <https://github.com/bluez/bluez/blob/master/profiles/input/input.conf> for full list of options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  General = {
    ClassicBondedOnly = true;
    IdleTimeout = 30;
  };
}
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

## `hardware.bluetooth.network`

Set configuration for the network service (/etc/bluetooth/network.conf). See <https://github.com/bluez/bluez/blob/master/profiles/network/network.conf> for full list of options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  General = {
    DisableSecurity = true;
  };
}
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

## `hardware.bluetooth.powerOnBoot`

Whether to power up the default Bluetooth controller on boot.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

## `hardware.bluetooth.settings`

Set configuration for system-wide bluetooth (/etc/bluetooth/main.conf). See <https://github.com/bluez/bluez/blob/master/src/main.conf> for full list of options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  General = {
    ControllerMode = "bredr";
  };
}
```

**Declared in:** [nixos/modules/services/hardware/bluetooth.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bluetooth.nix)

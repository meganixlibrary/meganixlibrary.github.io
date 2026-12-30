---
title: "services.hardware"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hardware"
license: "MIT"
options: 28
---

# services.hardware

## `services.hardware.argonone.enable`

Whether to enable the driver for Argon One Raspberry Pi case fan and power button.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/argonone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/argonone.nix)

## `services.hardware.argonone.package`

The argononed package to use.

**Type:** `package`

**Default:**

```nix
pkgs.argononed
```

**Declared in:** [nixos/modules/services/hardware/argonone.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/argonone.nix)

## `services.hardware.bolt.enable`

Whether to enable Bolt, a userspace daemon to enable security levels for Thunderbolt 3 on GNU/Linux.

Bolt is used by GNOME 3 to handle Thunderbolt settings.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/bolt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bolt.nix)

## `services.hardware.bolt.package`

The bolt package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bolt
```

**Declared in:** [nixos/modules/services/hardware/bolt.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/bolt.nix)

## `services.hardware.deepcool-digital-linux.enable`

Whether to enable DeepCool Digital monitoring daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/deepcool-digital-linux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/deepcool-digital-linux.nix)

## `services.hardware.deepcool-digital-linux.package`

The deepcool-digital-linux package to use.

**Type:** `package`

**Default:**

```nix
pkgs.deepcool-digital-linux
```

**Declared in:** [nixos/modules/services/hardware/deepcool-digital-linux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/deepcool-digital-linux.nix)

## `services.hardware.deepcool-digital-linux.extraArgs`

Extra command line arguments to be passed to the deepcool-digital-linux daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  # Change the update interval
  "--update 750"
  # Enable the alarm
  "--alarm"
]
```

**Declared in:** [nixos/modules/services/hardware/deepcool-digital-linux.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/deepcool-digital-linux.nix)

## `services.hardware.dell-bios-fan-control.enable`

Whether to enable One-shot service to disable dell bios fan control on startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/dell-bios-fan-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/dell-bios-fan-control.nix)

## `services.hardware.dell-bios-fan-control.package`

The dell-bios-fan-control package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dell-bios-fan-control
```

**Declared in:** [nixos/modules/services/hardware/dell-bios-fan-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/dell-bios-fan-control.nix)

## `services.hardware.lcd.client.enable`

Enable the LCD panel client (LCDproc)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.client.extraConfig`

Additional configuration added verbatim to the client config.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.client.restartForever`

Try restarting the client forever.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.server.enable`

Enable the LCD panel server (LCDd)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.server.extraConfig`

Additional configuration added verbatim to the server config.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.server.openPorts`

Open the ports in the firewall

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.server.usbGroup`

The group to use for settings permissions. This group must exist or you will have to create it.

**Type:** `string`

**Default:**

```nix
"dialout"
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.server.usbPermissions`

Set group-write permissions on a USB device.

A USB connected LCD panel will most likely require having its permissions modified for lcdd to write to it. Enabling this option sets group-write permissions on the device identified by `services.hardware.lcd.usbVid` and `services.hardware.lcd.usbPid`. In order to find the values, you can run the `lsusb` command. Example output:

```
Bus 005 Device 002: ID 0403:c630 Future Technology Devices International, Ltd lcd2usb interface
```

In this case the vendor id is 0403 and the product id is c630.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.server.usbPid`

The product ID of the USB device to claim.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.server.usbVid`

The vendor ID of the USB device to claim.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.serverHost`

Host on which LCDd is listening.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.lcd.serverPort`

Port on which LCDd is listening.

**Type:** `signed integer`

**Default:**

```nix
13666
```

**Declared in:** [nixos/modules/services/hardware/lcd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lcd.nix)

## `services.hardware.openrgb.enable`

Whether to enable OpenRGB server, for RGB lighting control.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/openrgb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/openrgb.nix)

## `services.hardware.openrgb.package`

The openrgb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openrgb
```

**Declared in:** [nixos/modules/services/hardware/openrgb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/openrgb.nix)

## `services.hardware.openrgb.motherboard`

CPU family of motherboard. Allows for addition motherboard i2c support.

**Type:** `null or one of "amd", "intel"`

**Default:**

```nix
if config.hardware.cpu.intel.updateMicrocode then "intel"
else if config.hardware.cpu.amd.updateMicrocode then "amd"
else null;
```

**Declared in:** [nixos/modules/services/hardware/openrgb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/openrgb.nix)

## `services.hardware.openrgb.server.port`

Set server port of openrgb.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6742
```

**Declared in:** [nixos/modules/services/hardware/openrgb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/openrgb.nix)

## `services.hardware.openrgb.startupProfile`

The profile file to load from "/var/lib/OpenRGB" at startup.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/openrgb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/openrgb.nix)

## `services.hardware.pommed.enable`

Whether to use the pommed tool to handle Apple laptop keyboard hotkeys.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/pommed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pommed.nix)

## `services.hardware.pommed.configFile`

The path to the `pommed.conf` file. Leave to null to use the default config file (`/etc/pommed.conf.mactel`). See the files `/etc/pommed.conf.mactel` and `/etc/pommed.conf.pmac` for examples to build on.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/pommed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/pommed.nix)

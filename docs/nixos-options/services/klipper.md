---
title: "services.klipper"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.klipper"
license: "MIT"
options: 22
---

# services.klipper

## `services.klipper.enable`

Whether to enable Klipper, the 3D printer firmware.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.package`

The klipper package to use.

**Type:** `package`

**Default:**

```nix
pkgs.klipper
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.apiSocket`

Path of the API socket to create.

**Type:** `null or absolute path`

**Default:**

```nix
"/run/klipper/api"
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.configDir`

Path to Klipper config file.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/klipper"
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.configFile`

Path to default Klipper config.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.extraSettings`

Extra lines to append to the generated Klipper configuration.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares`

Firmwares Klipper should manage

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mcu = {
    configFile = {
      _type = "literalExpression";
      text = "./klipper-firmware.cfg";
    };
    enable = true;
    enableKlipperFlash = true;
    serial = "/dev/serial/by-id/usb-Klipper_123ABCDEF";
  };
}
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.enable`

Whether to enable building of firmware for manual flashing .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.enableKlipperFlash`

Whether to enable flashings scripts for firmware. This will add `klipper-flash-$mcu` scripts to your environment which can be called to flash the firmware. Please check the configs at [klipper](https://github.com/Klipper3d/klipper/tree/master/config) whether your board supports flashing via `make flash` .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.package`

Path to the built firmware package.

**Type:** `null or package` (read only)

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.canbusNetwork`

CAN bus network this mcu is connected to. Defaults to can0 if canbus_uuid is set.

**Type:** `null or string`

**Default:**

```nix
if canbus_uuid != null then "can0" else null
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.canbus_uuid`

CAN bus uuid of this mcu. Derived from `service.klipper.settings` by default.

**Type:** `null or string`

**Default:**

```nix
config.services.klipper.settings.<name>.canbus_uuid
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.configFile`

Path to firmware config which is generated using `klipper-genconf`

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.klipperFlashPackage`

Path to the built klipper-flash package.

**Type:** `null or package` (read only)

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.firmwares.<name>.serial`

Path to serial port this mcu is connected to. Derived from `service.klipper.settings` by default.

**Type:** `null or absolute path`

**Default:**

```nix
config.services.klipper.settings.<name>.serial
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.group`

Group account under which Klipper runs.

If null is specified (default), a temporary user will be created by systemd.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.inputTTY`

Path of the virtual printer symlink to create.

**Type:** `absolute path`

**Default:**

```nix
"/run/klipper/tty"
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.logFile`

Path of the file Klipper should log to. If `null`, it logs to stdout, which is not recommended by upstream.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/var/lib/klipper/klipper.log"
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.mutableConfig`

Whether to manage the config outside of NixOS.

It will still be initialized with the defined NixOS config if the file doesn't already exist.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.octoprintIntegration`

Allows Octoprint to control Klipper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.settings`

Configuration for Klipper. See the [documentation](https://www.klipper3d.org/Overview.html#configuration-and-tuning-guides) for supported values.

**Type:** `null or (attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

## `services.klipper.user`

User account under which Klipper runs.

If null is specified (default), a temporary user will be created by systemd.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/klipper.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/klipper.nix)

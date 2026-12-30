---
title: "services.esphome"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.esphome"
license: "MIT"
options: 15
---

# services.esphome

## `services.esphome.enable`

Whether to enable ESPHome Device Builder, for making custom firmwares for ESP32/ESP8266.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.enableUnixSocket`

Listen on a unix socket `/run/esphome/esphome.sock` instead of the TCP port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.package`

The esphome-device-builder package to use.

**Type:** `package`

**Default:**

```nix
pkgs.esphome-device-builder
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.address`

ESPHome Device Builder HTTP address

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.allowedDevices`

A list of device nodes to which `esphome-device-builder` has access to. Refer to DeviceAllow in [`systemd.resource-control(5)`](https://www.freedesktop.org/software/systemd/man/systemd.resource-control.html) for more information. Beware that if a device is referred to by an absolute path instead of a device category, it will only allow devices that already are plugged in when the service is started.

**Type:** `list of string`

**Default:**

```nix
[
  "char-ttyS"
  "char-ttyUSB"
]
```

**Example:**

```nix
[
  "/dev/serial/by-id/usb-Silicon_Labs_CP2102_USB_to_UART_Bridge_Controller_0001-if00-port0"
]
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.environment`

Extra environment variables to pass to ESPHome. Secrets should be passed using the [`services.esphome.environmentFile`](#servicesesphomeenvironmentfile) option.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ESPHOME_TRUSTED_DOMAINS = "dashboard.example.com";
}
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.environmentFile`

Path to an environment file. Use this option for setting the dashboard password.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.extraArgs`

Extra command line arguments for the ESPHome Device Builder.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.logLevel`

Log level of the ESPHome Device Builder

**Type:** `one of "debug", "info", "warning", "error"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.openFirewall`

Whether to open the firewall for the specified port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.port`

ESPHome Device Builder HTTP port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6052
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.remoteBuildAddress`

Address of the remote build server

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.remoteBuildOnly`

Only run a headless remote build server and disable the local web dashboard

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.remoteBuildPort`

Port of the remote build server

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6055
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

## `services.esphome.trustedDomains`

Hostnames the WebSocket handshake trusts (case-insensitive, port-tolerant)

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/esphome.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/esphome.nix)

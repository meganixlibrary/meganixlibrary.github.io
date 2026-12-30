---
title: "services.ebusd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ebusd"
license: "MIT"
options: 22
---

# services.ebusd

## `services.ebusd.enable`

Whether to enable ebusd, a daemon for communication with eBUS heating systems.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.package`

The ebusd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ebusd
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.configpath`

Directory to read CSV config files from. This can be a local folder or a URL.

**Type:** `string`

**Default:**

```nix
"https://ebus.github.io/"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.device`

Use DEV as eBUS device \[/dev/ttyUSB0\]. This can be either: enh:DEVICE or enh:IP:PORT for enhanced device (only adapter v3 and newer), ens:DEVICE for enhanced high speed serial device (only adapter v3 and newer with firmware since 20220731), DEVICE for serial device (normal speed, for all other serial adapters like adapter v2 as well as adapter v3 in non-enhanced mode), or \[udp:\]IP:PORT for network device.

Source: <https://github.com/john30/ebusd/wiki/2.-Run#device-options>

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"IP:PORT"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.extraArguments`

Extra arguments to the ebus daemon

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.logs.all`

Only write log for matching `AREA`s (all\|main\|network\|bus\|device\|update\|other) below or equal to `LEVEL` (none\|error\|notice\|info\|debug)

**Type:** `one of "none", "error", "notice", "info", "debug"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.logs.bus`

Only write log for matching `AREA`s (all\|main\|network\|bus\|device\|update\|other) below or equal to `LEVEL` (none\|error\|notice\|info\|debug)

**Type:** `one of "none", "error", "notice", "info", "debug"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.logs.device`

Only write log for matching `AREA`s (all\|main\|network\|bus\|device\|update\|other) below or equal to `LEVEL` (none\|error\|notice\|info\|debug)

**Type:** `one of "none", "error", "notice", "info", "debug"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.logs.main`

Only write log for matching `AREA`s (all\|main\|network\|bus\|device\|update\|other) below or equal to `LEVEL` (none\|error\|notice\|info\|debug)

**Type:** `one of "none", "error", "notice", "info", "debug"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.logs.network`

Only write log for matching `AREA`s (all\|main\|network\|bus\|device\|update\|other) below or equal to `LEVEL` (none\|error\|notice\|info\|debug)

**Type:** `one of "none", "error", "notice", "info", "debug"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.logs.other`

Only write log for matching `AREA`s (all\|main\|network\|bus\|device\|update\|other) below or equal to `LEVEL` (none\|error\|notice\|info\|debug)

**Type:** `one of "none", "error", "notice", "info", "debug"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.logs.update`

Only write log for matching `AREA`s (all\|main\|network\|bus\|device\|update\|other) below or equal to `LEVEL` (none\|error\|notice\|info\|debug)

**Type:** `one of "none", "error", "notice", "info", "debug"`

**Default:**

```nix
"notice"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.mqtt.enable`

Whether to enable support for MQTT.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.mqtt.home-assistant`

Adds the Home Assistant topics to MQTT, read more at [MQTT Integration](https://github.com/john30/ebusd/wiki/MQTT-integration)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.mqtt.host`

Connect to MQTT broker on HOST.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.mqtt.password`

The MQTT password.

**Type:** `string`

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.mqtt.port`

The port on which to connect to MQTT

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1883
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.mqtt.retain`

Whether to enable set the retain flag on all topics instead of only selected global ones.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.mqtt.user`

The MQTT user to use

**Type:** `string`

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.port`

The port on which to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8888
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.readonly`

Only read from device, never write to it

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

## `services.ebusd.scanconfig`

Pick CSV config files matching initial scan ("none" or empty for no initial scan message, "full" for full scan, or a single hex address to scan, default is to send a broadcast ident message). If combined with --checkconfig, you can add scan message data as arguments for checking a particular scan configuration, e.g. "FF08070400/0AB5454850303003277201". For further details on this option, see [Automatic configuration](https://github.com/john30/ebusd/wiki/4.7.-Automatic-configuration).

**Type:** `string`

**Default:**

```nix
"full"
```

**Declared in:** [nixos/modules/services/home-automation/ebusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/ebusd.nix)

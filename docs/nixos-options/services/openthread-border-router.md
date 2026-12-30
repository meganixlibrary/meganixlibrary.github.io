---
title: "services.openthread-border-router"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openthread-border-router"
license: "MIT"
options: 18
---

# services.openthread-border-router

## `services.openthread-border-router.enable`

Whether to enable the OpenThread Border Router.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.package`

The openthread-border-router package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openthread-border-router
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.backboneInterfaces`

The network interfaces on which to advertise the thread ipv6 mesh prefix. Can be specified multiple times.

**Type:** `list of string`

**Default:**

```nix
[
  "eth0"
]
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.extraArgs`

Extra arguments to pass to the otbr-agent daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--radio-version"
]
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.interfaceName`

The network interface to create for thread packets.

**Type:** `string`

**Default:**

```nix
"wpan0"
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.logLevel`

The level to use when logging messages.

**Type:** `one of "alert", "crit", "debug", "emerg", "err", "info", "notice", "warning"`

**Default:**

```nix
"err"
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.openFirewall`

Whether to open the firewall for the REST API and web interface ports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.radio.baudRate`

The baud rate of the radio device. Ignored if [`services.openthread-border-router.radio.url`](#servicesopenthread-border-routerradiourl) is set.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
115200
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.radio.device`

The device name of the serial port of the radio device. Ignored if [`services.openthread-border-router.radio.url`](#servicesopenthread-border-routerradiourl) is set.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.radio.extraDevices`

Extra devices to add to the radio device.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "trel://eth0"
]
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.radio.flowControl`

Enable hardware flow control. Ignored if [`services.openthread-border-router.radio.url`](#servicesopenthread-border-routerradiourl) is set.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.radio.url`

The URL of the radio device to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"spinel+hdlc+uart:///dev/ttyUSB0?uart-baudrate=460800&uart-flow-control"
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.radio.urlQueryString`

Extra URL query string parameters. Ignored if [`services.openthread-border-router.radio.url`](#servicesopenthread-border-routerradiourl) is set.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"bus-latency=100&region=ca"
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.rest.listenAddress`

The address on which to listen for REST API requests.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.rest.listenPort`

The port on which to listen for REST API requests. Warning: the web interface relies on this value being set to 8081.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8081
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.web.enable`

Whether to enable the web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.web.listenAddress`

The address on which the web interface should listen.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

## `services.openthread-border-router.web.listenPort`

The port on which the web interface should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8082
```

**Declared in:** [nixos/modules/services/home-automation/openthread-border-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/openthread-border-router.nix)

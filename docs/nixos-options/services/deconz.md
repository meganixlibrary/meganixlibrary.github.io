---
title: "services.deconz"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.deconz"
license: "MIT"
options: 11
---

# services.deconz

## `services.deconz.enable`

Whether to enable deCONZ, a Zigbee gateway for use with ConBee/RaspBee hardware (https://phoscon.de/).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.package`

The deconz package to use.

**Type:** `package`

**Default:**

```nix
pkgs.deconz
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.allowRebootSystem`

Whether to enable rebooting the system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.allowRestartService`

Whether to enable killing/restarting processes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.allowSetSystemTime`

Whether to enable setting the system time.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.device`

Force deCONZ to use a specific USB device (e.g. /dev/ttyACM0). By default it does a search.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.extraArgs`

Extra command line arguments for deCONZ, see <https://github.com/dresden-elektronik/deconz-rest-plugin/wiki/deCONZ-command-line-parameters>.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--dbg-info=1"
  "--dbg-err=2"
]
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.httpPort`

TCP port for the web server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
80
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.listenAddress`

Pin deCONZ to the network interface specified through the provided IP address. This applies for the webserver as well as the websocket notifications.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.openFirewall`

Whether to enable opening up the service ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

## `services.deconz.wsPort`

TCP port for the WebSocket.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Declared in:** [nixos/modules/services/networking/deconz.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/deconz.nix)

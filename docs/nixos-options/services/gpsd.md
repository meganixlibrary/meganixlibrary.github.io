---
title: "services.gpsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gpsd"
license: "MIT"
options: 8
---

# services.gpsd

## `services.gpsd.enable`

Whether to enable `gpsd`, a GPS service daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

## `services.gpsd.debugLevel`

The debugging level.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

## `services.gpsd.devices`

List of devices that `gpsd` should subscribe to.

A device may be a local serial device for GPS input, or a URL of the form: `[{dgpsip|ntrip}://][user:passwd@]host[:port][/stream]` in which case it specifies an input source for DGPS or ntrip data.

**Type:** `list of string`

**Default:**

```nix
[
  "/dev/ttyUSB0"
]
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

## `services.gpsd.extraArgs`

A list of extra command line arguments to pass to gpsd. Check `gpsd(8)` mangpage for possible arguments.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-r"
  "-s"
  "19200"
]
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

## `services.gpsd.listenany`

Listen on all addresses rather than just loopback.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

## `services.gpsd.nowait`

don't wait for client connects to poll GPS

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

## `services.gpsd.port`

The port where to listen for TCP connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2947
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

## `services.gpsd.readonly`

Whether to enable the broken-device-safety, otherwise known as read-only mode. Some popular bluetooth and USB receivers lock up or become totally inaccessible when probed or reconfigured. This switch prevents gpsd from writing to a receiver. This means that gpsd cannot configure the receiver for optimal performance, but it also means that gpsd cannot break the receiver. A better solution would be for Bluetooth to not be so fragile. A platform independent method to identify serial-over-Bluetooth devices would also be nice.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/gpsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/gpsd.nix)

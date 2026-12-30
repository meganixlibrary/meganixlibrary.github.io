---
title: "services.matterjs-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matterjs-server"
license: "MIT"
options: 7
---

# services.matterjs-server

## `services.matterjs-server.enable`

Whether to enable matterjs-server, a Matter Controller WebSocket server based on Matter.js.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/matterjs-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matterjs-server.nix)

## `services.matterjs-server.package`

The matterjs-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.matterjs-server
```

**Declared in:** [nixos/modules/services/home-automation/matterjs-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matterjs-server.nix)

## `services.matterjs-server.bluetoothSupport`

Whether to enable BLE (Bluetooth Low Energy) commissioning support. Select an adapter with `--bluetooth-adapter=<id>` in [`services.matterjs-server.extraArgs`](#servicesmatterjs-serverextraargs) .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/matterjs-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matterjs-server.nix)

## `services.matterjs-server.extraArgs`

Additional command-line arguments passed to `matterjs-server`. See `matterjs-server --help` for the full list of options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--primary-interface=enp11s0"
  "--log-level=debug"
]
```

**Declared in:** [nixos/modules/services/home-automation/matterjs-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matterjs-server.nix)

## `services.matterjs-server.listenAddress`

IP address the WebSocket API binds to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/home-automation/matterjs-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matterjs-server.nix)

## `services.matterjs-server.openFirewall`

Whether to open the WebSocket API port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/matterjs-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matterjs-server.nix)

## `services.matterjs-server.port`

TCP port the WebSocket API listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5580
```

**Declared in:** [nixos/modules/services/home-automation/matterjs-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/matterjs-server.nix)

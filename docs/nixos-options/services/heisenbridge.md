---
title: "services.heisenbridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.heisenbridge"
license: "MIT"
options: 12
---

# services.heisenbridge

## `services.heisenbridge.enable`

Whether to enable the Matrix to IRC bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.package`

The heisenbridge package to use.

**Type:** `package`

**Default:**

```nix
pkgs.heisenbridge
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.address`

Address to listen on. IPv6 does not seem to be supported.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.debug`

More verbose logging. Recommended during initial setup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.extraArgs`

Heisenbridge is configured over the command line. Append extra arguments here

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.homeserver`

The URL to the home server for client-server API calls

**Type:** `string`

**Example:**

```nix
"http://localhost:8008"
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.identd.enable`

Whether to enable identd service support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.identd.port`

identd listen port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
113
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.namespaces`

Configure the 'namespaces' section of the registration.yml for the bridge and the server

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{
  aliases = [ ];
  rooms = [ ];
  users = [
    {
      exclusive = true;
      regex = "@irc_.*";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.owner`

Set owner MXID otherwise first talking local user will claim the bridge

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"@admin:example.org"
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.port`

The port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9898
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

## `services.heisenbridge.registrationUrl`

The URL where the application service is listening for HS requests, from the Matrix HS perspective.# The default value assumes the bridge runs on the same host as the home server, in the same network.

**Type:** `string`

**Default:**

```nix
"http://$\${cfg.address}:$\${toString cfg.port}"
```

**Example:**

```nix
"https://matrix.example.org"
```

**Declared in:** [nixos/modules/services/misc/heisenbridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/heisenbridge.nix)

---
title: "services.devpi-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.devpi-server"
license: "MIT"
options: 9
---

# services.devpi-server

## `services.devpi-server.enable`

Whether to enable Devpi Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.package`

The devpi-server package to use.

**Type:** `package`

**Default:**

```nix
pkgs.devpi-server
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.extraPackages`

Plugins and extra Python packages to be available to devpi-server.

**Type:** `(function that evaluates to a(n) list of package) or (list of package) convertible to it`

**Default:**

```nix
ps: [ ]
```

**Example:**

```nix
ps: with ps; [ devpi-web devpi-ldap ]
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.host`

domain/ip address to listen on

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.openFirewall`

Whether to enable opening the default ports in the firewall for Devpi Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.port`

The port on which Devpi Server will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3141
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.primaryUrl`

Url for the primary node. Required option for replica nodes.

**Type:** `string`

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.replica`

Run node as a replica. Requires the secretFile option and the primaryUrl to be enabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

## `services.devpi-server.secretFile`

Path to a shared secret file used for synchronization, Required for all nodes in a replica/primary setup.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/devpi-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/devpi-server.nix)

---
title: "services.rosenpass"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rosenpass"
license: "MIT"
options: 13
---

# services.rosenpass

## `services.rosenpass.enable`

Whether to enable Rosenpass.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.package`

The rosenpass package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rosenpass
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.defaultDevice`

Name of the network interface to use for all peers by default.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"wg0"
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings`

Configuration for Rosenpass, see <https://rosenpass.eu/> for further information.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.listen`

List of local endpoints to listen for connections.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "0.0.0.0:10000" ]
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.peers`

List of peers to exchange keys with.

**Type:** `list of (open submodule of (TOML value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.peers.*.device`

Name of the local WireGuard interface to use for this peer.

**Type:** `string`

**Default:**

```nix
config.services.rosenpass.defaultDevice
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.peers.*.endpoint`

Endpoint of the remote Rosenpass peer.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.peers.*.peer`

WireGuard public key corresponding to the remote Rosenpass peer.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.peers.*.public_key`

Path to a file containing the public key of the remote Rosenpass peer.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.public_key`

Path to a file containing the public key of the local Rosenpass peer. Generate this by running `rosenpass gen-keys`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.secret_key`

Path to a file containing the secret key of the local Rosenpass peer. Generate this by running `rosenpass gen-keys`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

## `services.rosenpass.settings.verbosity`

Verbosity of output produced by the service.

**Type:** `one of "Verbose", "Quiet"`

**Default:**

```nix
"Quiet"
```

**Declared in:** [nixos/modules/services/networking/rosenpass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rosenpass.nix)

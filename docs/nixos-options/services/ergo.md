---
title: "services.ergo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ergo"
license: "MIT"
options: 11
---

# services.ergo

## `services.ergo.enable`

Whether to enable Ergo service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.api.keyHash`

Hex-encoded Blake2b256 hash of an API key as a 64-chars long Base16 string.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"324dcf027dd4a30a932c441f365a25e86b173defa4b8e58948253471b81b72cf"
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.api.listen.ip`

IP address that the Ergo node API should listen on if `api.keyHash` is defined.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.api.listen.port`

Listen port for the API endpoint if `api.keyHash` is defined.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9052
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.dataDir`

The data directory for the Ergo node.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/ergo"
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.group`

The group as which to run the Ergo node.

**Type:** `string`

**Default:**

```nix
config.services.ergo.user
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.listen.ip`

IP address on which the Ergo node should listen.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.listen.port`

Listen port for the Ergo node.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9006
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.openFirewall`

Open ports in the firewall for the Ergo node as well as the API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.testnet`

Connect to testnet network instead of the default mainnet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

## `services.ergo.user`

The user as which to run the Ergo node.

**Type:** `string`

**Default:**

```nix
"ergo"
```

**Declared in:** [nixos/modules/services/networking/ergo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ergo.nix)

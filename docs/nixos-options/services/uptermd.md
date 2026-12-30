---
title: "services.uptermd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.uptermd"
license: "MIT"
options: 6
---

# services.uptermd

## `services.uptermd.enable`

Whether to enable uptermd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/uptermd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/uptermd.nix)

## `services.uptermd.extraFlags`

Extra flags passed to the uptermd command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--debug"
]
```

**Declared in:** [nixos/modules/services/networking/uptermd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/uptermd.nix)

## `services.uptermd.hostKey`

Path to SSH host key. If not defined, an ed25519 keypair is generated automatically.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/upterm_host_ed25519_key"
```

**Declared in:** [nixos/modules/services/networking/uptermd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/uptermd.nix)

## `services.uptermd.listenAddress`

Address the server will listen on.

**Type:** `string`

**Default:**

```nix
"[::]"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/networking/uptermd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/uptermd.nix)

## `services.uptermd.openFirewall`

Whether to open the firewall for the port in [`services.uptermd.port`](#servicesuptermdport).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/uptermd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/uptermd.nix)

## `services.uptermd.port`

Port the server will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2222
```

**Declared in:** [nixos/modules/services/networking/uptermd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/uptermd.nix)

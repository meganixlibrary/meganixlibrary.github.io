---
title: "services.nbd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nbd"
license: "MIT"
options: 8
---

# services.nbd

## `services.nbd.server.enable`

Whether to enable the Network Block Device (nbd) server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

## `services.nbd.server.exports`

Files or block devices to make available over the network.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

## `services.nbd.server.exports.<name>.allowAddresses`

IPs and subnets that are authorized to connect for this device. If not specified, the server will allow all connections.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "10.10.0.0/24"
  "127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

## `services.nbd.server.exports.<name>.extraOptions`

Extra options for this export. See `nbd-server(5)`.

**Type:** `attribute set of (boolean or signed integer or floating point number or string)`

**Default:**

```nix
{
  flush = true;
  fua = true;
}
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

## `services.nbd.server.exports.<name>.path`

File or block device to export.

**Type:** `string`

**Example:**

```nix
"/dev/sdb1"
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

## `services.nbd.server.extraOptions`

Extra options for the server. See `nbd-server(5)`.

**Type:** `attribute set of (boolean or signed integer or floating point number or string)`

**Default:**

```nix
{
  allowlist = false;
}
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

## `services.nbd.server.listenAddress`

Address to listen on. If not specified, the server will listen on all interfaces.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10.10.0.1"
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

## `services.nbd.server.listenPort`

Port to listen on. The port is NOT automatically opened in the firewall.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
10809
```

**Declared in:** [nixos/modules/services/networking/nbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nbd.nix)

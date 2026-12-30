---
title: "services.flood"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flood"
license: "MIT"
options: 6
---

# services.flood

## `services.flood.enable`

Whether to enable flood.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/flood.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flood.nix)

## `services.flood.package`

The flood package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flood
```

**Declared in:** [nixos/modules/services/torrent/flood.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flood.nix)

## `services.flood.extraArgs`

Extra arguments passed to `flood`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--baseuri=/"
]
```

**Declared in:** [nixos/modules/services/torrent/flood.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flood.nix)

## `services.flood.host`

Host to bind webserver.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"::"
```

**Declared in:** [nixos/modules/services/torrent/flood.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flood.nix)

## `services.flood.openFirewall`

Whether to open the firewall for the port in [`services.flood.port`](#servicesfloodport).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/flood.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flood.nix)

## `services.flood.port`

Port to bind webserver.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Example:**

```nix
3001
```

**Declared in:** [nixos/modules/services/torrent/flood.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flood.nix)

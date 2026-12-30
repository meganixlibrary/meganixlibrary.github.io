---
title: "services.redlib"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.redlib"
license: "MIT"
options: 6
---

# services.redlib

## `services.redlib.enable`

Whether to enable Private front-end for Reddit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/redlib.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redlib.nix)

## `services.redlib.package`

The redlib package to use.

**Type:** `package`

**Default:**

```nix
pkgs.redlib
```

**Declared in:** [nixos/modules/services/misc/redlib.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redlib.nix)

## `services.redlib.address`

The address to listen on

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/redlib.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redlib.nix)

## `services.redlib.openFirewall`

Open ports in the firewall for the redlib web interface

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/redlib.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redlib.nix)

## `services.redlib.port`

The port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
8000
```

**Declared in:** [nixos/modules/services/misc/redlib.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redlib.nix)

## `services.redlib.settings`

See [GitHub](https://github.com/redlib-org/redlib/tree/main?tab=readme-ov-file#configuration) for available settings.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/redlib.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/redlib.nix)

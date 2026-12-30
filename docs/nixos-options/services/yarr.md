---
title: "services.yarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.yarr"
license: "MIT"
options: 7
---

# services.yarr

## `services.yarr.enable`

Whether to enable Yet another rss reader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/yarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/yarr.nix)

## `services.yarr.package`

The yarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yarr
```

**Declared in:** [nixos/modules/services/misc/yarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/yarr.nix)

## `services.yarr.address`

Address to run server on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/yarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/yarr.nix)

## `services.yarr.authFilePath`

Path to a file containing username:password. `null` means no authentication required to use the service.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/yarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/yarr.nix)

## `services.yarr.baseUrl`

Base path of the service url.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/yarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/yarr.nix)

## `services.yarr.environmentFile`

Environment file for specifying additional settings such as secrets.

See `yarr -help` for all available options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/yarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/yarr.nix)

## `services.yarr.port`

Port to run server on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7070
```

**Declared in:** [nixos/modules/services/misc/yarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/yarr.nix)

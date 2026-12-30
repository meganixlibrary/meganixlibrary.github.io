---
title: "services.headphones"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.headphones"
license: "MIT"
options: 7
---

# services.headphones

## `services.headphones.enable`

Whether to enable the headphones server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/headphones.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/headphones.nix)

## `services.headphones.configFile`

Path to config file.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.headphones.dataDir}/config.ini"
```

**Declared in:** [nixos/modules/services/misc/headphones.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/headphones.nix)

## `services.headphones.dataDir`

Path where to store data files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/headphones"
```

**Declared in:** [nixos/modules/services/misc/headphones.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/headphones.nix)

## `services.headphones.group`

Group to run the service as

**Type:** `string`

**Default:**

```nix
"headphones"
```

**Declared in:** [nixos/modules/services/misc/headphones.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/headphones.nix)

## `services.headphones.host`

Host to listen on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/misc/headphones.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/headphones.nix)

## `services.headphones.port`

Port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8181
```

**Declared in:** [nixos/modules/services/misc/headphones.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/headphones.nix)

## `services.headphones.user`

User to run the service as

**Type:** `string`

**Default:**

```nix
"headphones"
```

**Declared in:** [nixos/modules/services/misc/headphones.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/headphones.nix)

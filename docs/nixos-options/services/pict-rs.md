---
title: "services.pict-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pict-rs"
license: "MIT"
options: 7
---

# services.pict-rs

## `services.pict-rs.enable`

Whether to enable pict-rs server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/pict-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pict-rs.nix)

## `services.pict-rs.package`

The pict-rs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pict-rs
```

**Declared in:** [nixos/modules/services/web-apps/pict-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pict-rs.nix)

## `services.pict-rs.address`

The IPv4 address to deploy the service to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/pict-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pict-rs.nix)

## `services.pict-rs.dataDir`

The directory where to store the uploaded images & database.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pict-rs"
```

**Declared in:** [nixos/modules/services/web-apps/pict-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pict-rs.nix)

## `services.pict-rs.port`

The port which to bind the service to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-apps/pict-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pict-rs.nix)

## `services.pict-rs.repoPath`

The directory where to store the database. This option takes precedence over dataDir.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/pict-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pict-rs.nix)

## `services.pict-rs.storePath`

The directory where to store the uploaded images. This option takes precedence over dataDir.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/pict-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/pict-rs.nix)

---
title: "services.lxd-image-server"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lxd-image-server"
license: "MIT"
options: 5
---

# services.lxd-image-server

## `services.lxd-image-server.enable`

Whether to enable lxd-image-server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/lxd-image-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxd-image-server.nix)

## `services.lxd-image-server.group`

Group assigned to the user and the webroot directory.

**Type:** `string`

**Default:**

```nix
"nginx"
```

**Example:**

```nix
"www-data"
```

**Declared in:** [nixos/modules/services/networking/lxd-image-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxd-image-server.nix)

## `services.lxd-image-server.nginx.enable`

Whether to enable nginx.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/lxd-image-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxd-image-server.nix)

## `services.lxd-image-server.nginx.domain`

Domain to use for nginx virtual host.

**Type:** `string`

**Example:**

```nix
"images.example.org"
```

**Declared in:** [nixos/modules/services/networking/lxd-image-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxd-image-server.nix)

## `services.lxd-image-server.settings`

Configuration for lxd-image-server.

Example see <https://github.com/Avature/lxd-image-server/blob/master/config.toml>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/lxd-image-server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxd-image-server.nix)

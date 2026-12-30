---
title: "services.rmfakecloud"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rmfakecloud"
license: "MIT"
options: 7
---

# services.rmfakecloud

## `services.rmfakecloud.enable`

Whether to enable rmfakecloud remarkable self-hosted cloud.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/rmfakecloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rmfakecloud.nix)

## `services.rmfakecloud.package`

The rmfakecloud package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rmfakecloud
```

**Declared in:** [nixos/modules/services/misc/rmfakecloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rmfakecloud.nix)

## `services.rmfakecloud.environmentFile`

Path to an environment file loaded for the rmfakecloud service.

This can be used to securely store tokens and secrets outside of the world-readable Nix store. Since this file is read by systemd, it may have permission 0400 and be owned by root.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/secrets/rmfakecloud.env"
```

**Declared in:** [nixos/modules/services/misc/rmfakecloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rmfakecloud.nix)

## `services.rmfakecloud.extraSettings`

Extra settings in the form of a set of key-value pairs. For tokens and secrets, use `environmentFile` instead.

Available settings are listed on https://ddvk.github.io/rmfakecloud/install/configuration/.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DATADIR = "/custom/path/for/rmfakecloud/data";
}
```

**Declared in:** [nixos/modules/services/misc/rmfakecloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rmfakecloud.nix)

## `services.rmfakecloud.logLevel`

Logging level.

**Type:** `one of "info", "debug", "warn", "error"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/misc/rmfakecloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rmfakecloud.nix)

## `services.rmfakecloud.port`

Listening port number.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/rmfakecloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rmfakecloud.nix)

## `services.rmfakecloud.storageUrl`

URL used by the tablet to access the rmfakecloud service.

**Type:** `string`

**Example:**

```nix
"https://local.appspot.com"
```

**Declared in:** [nixos/modules/services/misc/rmfakecloud.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rmfakecloud.nix)

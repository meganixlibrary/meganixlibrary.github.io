---
title: "services.koito"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.koito"
license: "MIT"
options: 8
---

# services.koito

## `services.koito.enable`

Whether to enable koito.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

## `services.koito.package`

The koito package to use.

**Type:** `package`

**Default:**

```nix
pkgs.koito
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

## `services.koito.environment`

Environment variables to pass to the Koito service. See <https://koito.io/reference/configuration/> for available options.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  KOITO_DEFAULT_THEME = "black";
  KOITO_LOGIN_GATE = "true";
}
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

## `services.koito.environment.KOITO_BIND_ADDR`

The IP address to bind the Koito server to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

## `services.koito.environment.KOITO_CONFIG_DIR`

Directory for Koito import folders and image caches.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/koito"
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

## `services.koito.environment.KOITO_LISTEN_PORT`

TCP port for the Koito server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4110
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

## `services.koito.environmentFile`

Path of a file with extra environment variables to be loaded from disk. This file is not added to the nix store, so it can be used to pass secrets to Koito. See <https://koito.io/reference/configuration/> for available options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/koito"
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

## `services.koito.openFirewall`

Open the appropriate ports in the firewall for Koito.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/koito.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/koito.nix)

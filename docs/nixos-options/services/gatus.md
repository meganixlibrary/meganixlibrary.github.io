---
title: "services.gatus"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gatus"
license: "MIT"
options: 7
---

# services.gatus

## `services.gatus.enable`

Whether to enable Gatus.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/gatus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gatus.nix)

## `services.gatus.package`

The gatus package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gatus
```

**Declared in:** [nixos/modules/services/monitoring/gatus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gatus.nix)

## `services.gatus.configFile`

Path to the Gatus configuration file. Overrides any configuration made using the `settings` option.

**Type:** `absolute path`

**Default:**

```nix
(pkgs.formats.yaml { }).generate "gatus.yaml" config.services.gatus.settings
```

**Declared in:** [nixos/modules/services/monitoring/gatus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gatus.nix)

## `services.gatus.environmentFile`

File to load as environment file. Environmental variables from this file can be interpolated in the configuration file using `${VARIABLE}`. This is useful to avoid putting secrets into the nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/gatus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gatus.nix)

## `services.gatus.openFirewall`

Whether to open the firewall for the Gatus web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/gatus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gatus.nix)

## `services.gatus.settings`

Configuration for Gatus. Supported options can be found at the [docs](https://gatus.io/docs).

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  web.port = 8080;
  endpoints = [{
    name = "website";
    url = "https://twin.sh/health";
    interval = "5m";
    conditions = [
      "[STATUS] == 200"
      "[BODY].status == UP"
      "[RESPONSE_TIME] < 300"
    ];
  }];
}
```

**Declared in:** [nixos/modules/services/monitoring/gatus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gatus.nix)

## `services.gatus.settings.web.port`

The TCP port to serve the Gatus service at.

**Type:** `signed integer`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/monitoring/gatus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/gatus.nix)

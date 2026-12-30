---
title: "services.invidious-router"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.invidious-router"
license: "MIT"
options: 8
---

# services.invidious-router

## `services.invidious-router.enable`

Whether to enable the invidious-router service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

## `services.invidious-router.package`

The invidious-router package to use.

**Type:** `package`

**Default:**

```nix
pkgs.invidious-router
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

## `services.invidious-router.address`

Address on which invidious-router should listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

## `services.invidious-router.nginx.enable`

Whether to enable Automatic nginx proxy configuration .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

## `services.invidious-router.nginx.domain`

The domain on which invidious-router should be served.

**Type:** `string`

**Example:**

```nix
"invidious-router.example.com"
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

## `services.invidious-router.nginx.extraDomains`

Additional domains to serve invidious-router on.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

## `services.invidious-router.port`

Port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8050
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

## `services.invidious-router.settings`

Configuration for invidious-router. Check <https://gitlab.com/gaincoder/invidious-router#configuration> for configuration options.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{
  api = {
    allowed_regions = [
      "AT"
      "DE"
      "CH"
    ];
    enabled = true;
    filter_regions = true;
    url = "https://api.invidious.io/instances.json";
  };
  app = {
    enable_youtube_fallback = false;
    listen = "127.0.0.1:8050";
    reload_instance_list_interval = "60s";
  };
  healthcheck = {
    allowed_status_codes = [
      200
    ];
    filter_by_response_time = {
      enabled = true;
      qty_of_top_results = 3;
    };
    interval = "10s";
    minimum_ratio = 0.2;
    path = "/";
    remove_no_ratio = true;
    text_not_present = "YouTube is currently trying to block Invidious instances";
    timeout = "1s";
  };
}
```

**Declared in:** [nixos/modules/services/misc/invidious-router.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/invidious-router.nix)

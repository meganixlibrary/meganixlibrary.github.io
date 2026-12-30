---
title: "services.grafana-image-renderer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grafana-image-renderer"
license: "MIT"
options: 5
---

# services.grafana-image-renderer

## `services.grafana-image-renderer.enable`

Whether to enable grafana-image-renderer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/grafana-image-renderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-image-renderer.nix)

## `services.grafana-image-renderer.provisionGrafana`

Whether to enable Grafana configuration for grafana-image-renderer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/grafana-image-renderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-image-renderer.nix)

## `services.grafana-image-renderer.settings`

Configuration attributes for `grafana-image-renderer`.

**Type:** `open submodule of attribute set of attribute set of (string or signed integer or boolean or list of (string or signed integer))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/grafana-image-renderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-image-renderer.nix)

## `services.grafana-image-renderer.settings.browser.path`

Path to the executable of the chromium to use.

**Type:** `absolute path`

**Default:**

```nix
lib.getExe pkgs.chromium
```

**Declared in:** [nixos/modules/services/monitoring/grafana-image-renderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-image-renderer.nix)

## `services.grafana-image-renderer.settings.server.addr`

Listen address of the service.

**Type:** `string`

**Default:**

```nix
"localhost:8081"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-image-renderer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-image-renderer.nix)

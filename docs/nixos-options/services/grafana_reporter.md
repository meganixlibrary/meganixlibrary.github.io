---
title: "services.grafana_reporter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grafana_reporter"
license: "MIT"
options: 7
---

# services.grafana_reporter

## `services.grafana_reporter.enable`

Whether to enable grafana_reporter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/grafana-reporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-reporter.nix)

## `services.grafana_reporter.addr`

Listening address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-reporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-reporter.nix)

## `services.grafana_reporter.grafana.addr`

Grafana address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-reporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-reporter.nix)

## `services.grafana_reporter.grafana.port`

Grafana port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/monitoring/grafana-reporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-reporter.nix)

## `services.grafana_reporter.grafana.protocol`

Grafana protocol.

**Type:** `one of "http", "https"`

**Default:**

```nix
"http"
```

**Declared in:** [nixos/modules/services/monitoring/grafana-reporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-reporter.nix)

## `services.grafana_reporter.port`

Listening port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8686
```

**Declared in:** [nixos/modules/services/monitoring/grafana-reporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-reporter.nix)

## `services.grafana_reporter.templateDir`

Optional template directory to use custom tex templates

**Type:** `string or absolute path`

**Default:**

```nix
pkgs.grafana_reporter
```

**Declared in:** [nixos/modules/services/monitoring/grafana-reporter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/grafana-reporter.nix)

---
title: "services.trickster"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.trickster"
license: "MIT"
options: 10
---

# services.trickster

## `services.trickster.enable`

Enable Trickster.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.package`

The trickster package to use.

**Type:** `package`

**Default:**

```nix
pkgs.trickster
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.configFile`

Path to configuration file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.instance-id`

Instance ID for when running multiple processes (default null).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.log-level`

Level of Logging to use (debug, info, warn, error) (default "info").

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.metrics-port`

Port that the /metrics endpoint will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8082
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.origin-type`

Type of origin (prometheus, influxdb)

**Type:** `one of "prometheus", "influxdb"`

**Default:**

```nix
"prometheus"
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.origin-url`

URL to the Origin. Enter it like you would in grafana, e.g., http://prometheus:9090 (default http://prometheus:9090).

**Type:** `string`

**Default:**

```nix
"http://prometheus:9090"
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.profiler-port`

Port that the /debug/pprof endpoint will listen on.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

## `services.trickster.proxy-port`

Port that the Proxy server will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9090
```

**Declared in:** [nixos/modules/services/networking/trickster.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/trickster.nix)

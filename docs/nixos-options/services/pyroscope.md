---
title: "services.pyroscope"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pyroscope"
license: "MIT"
options: 8
---

# services.pyroscope

## `services.pyroscope.enable`

Whether to enable Pyroscope.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

## `services.pyroscope.package`

The pyroscope package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pyroscope
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

## `services.pyroscope.configFile`

Specify a path to a configuration file that Pyroscope should use.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

## `services.pyroscope.extraFlags`

Additional arguments to pass to pyroscope

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

## `services.pyroscope.openFirewall`

Whether or not to open the firewall for this service

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

## `services.pyroscope.settings`

Specify the configuration for Pyroscope in Nix.

See <https://grafana.com/docs/pyroscope/latest/configure-server/reference-configuration-parameters/> for available options.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

## `services.pyroscope.settings.server.http_listen_address`

The server listen address

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

## `services.pyroscope.settings.server.http_listen_port`

The port that Pyroscope should run on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4040
```

**Declared in:** [nixos/modules/services/monitoring/pyroscope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/pyroscope.nix)

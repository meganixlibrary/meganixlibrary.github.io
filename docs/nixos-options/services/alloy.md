---
title: "services.alloy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.alloy"
license: "MIT"
options: 7
---

# services.alloy

## `services.alloy.enable`

Whether to enable Grafana Alloy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/alloy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alloy.nix)

## `services.alloy.package`

The grafana-alloy package to use.

**Type:** `package`

**Default:**

```nix
pkgs.grafana-alloy
```

**Declared in:** [nixos/modules/services/monitoring/alloy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alloy.nix)

## `services.alloy.checkConfig`

Check the configuration with `alloy validate` when building the system. This catches syntax errors, unknown components and component names declared more than once across files, which would otherwise only show up as a failed reload at runtime.

Covers the `alloy/*.alloy` files in [`environment.etc`](../environment.md#environmentetc) when `configPath` is `/etc/alloy`, and a `configPath` in the Nix store. Other paths are not checked.

When cross compiling, the check runs `package` built for the build platform. This does not work for a package changed with `override` or `overrideAttrs`, so disable the check in that case.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/alloy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alloy.nix)

## `services.alloy.checkConfigFlags`

Extra command-line flags passed to `alloy validate` when [`services.alloy.checkConfig`](#servicesalloycheckconfig) is enabled.

See <https://grafana.com/docs/alloy/latest/reference/cli/validate/>

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--stability.level=experimental"
  "--config.format=promtail"
]
```

**Declared in:** [nixos/modules/services/monitoring/alloy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alloy.nix)

## `services.alloy.configPath`

Alloy configuration file/directory path.

We default to `/etc/alloy` here, and expect the user to configure a configuration file via `environment.etc."alloy/config.alloy"`.

This allows config reload, contrary to specifying a store path.

All `.alloy` files in the same directory (ignoring subdirs) are also honored and are added to `systemd.services.alloy.reloadTriggers` to enable config reload during nixos-rebuild switch.

This can also point to another directory containing `*.alloy` files, or a single Alloy file in the Nix store (at the cost of reload).

Component names must be unique across all Alloy configuration files, and configuration blocks must not be repeated.

Alloy will continue to run if subsequent reloads of the configuration file fail, potentially marking components as unhealthy depending on the nature of the failure. When this happens, Alloy will continue functioning in the last valid state.

**Type:** `absolute path`

**Default:**

```nix
"/etc/alloy"
```

**Declared in:** [nixos/modules/services/monitoring/alloy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alloy.nix)

## `services.alloy.environmentFile`

EnvironmentFile as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/alloy.env"
```

**Declared in:** [nixos/modules/services/monitoring/alloy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alloy.nix)

## `services.alloy.extraFlags`

Extra command-line flags passed to `alloy run`.

See <https://grafana.com/docs/alloy/latest/reference/cli/run/>

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--server.http.listen-addr=127.0.0.1:12346"
  "--disable-reporting"
]
```

**Declared in:** [nixos/modules/services/monitoring/alloy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/alloy.nix)

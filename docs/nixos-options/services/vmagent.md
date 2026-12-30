---
title: "services.vmagent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vmagent"
license: "MIT"
options: 9
---

# services.vmagent

## `services.vmagent.enable`

Whether to enable VictoriaMetrics's `vmagent`.

`vmagent` efficiently scrape metrics from Prometheus-compatible exporters

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.package`

The vmagent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vmagent
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.checkConfig`

Check configuration.

If you use credentials stored in external files (`environmentFile`, etc), they will not be visible and it will report errors, despite a correct configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.extraArgs`

Extra args to pass to `vmagent`. See the docs: <https://docs.victoriametrics.com/vmagent.html#advanced-usage> or `vmagent -help` for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.openFirewall`

Whether to open the firewall for the default ports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.prometheusConfig`

Config for prometheus style metrics

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.remoteWrite.basicAuthPasswordFile`

File that contains the Basic Auth password used to connect to remote_write endpoint

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.remoteWrite.basicAuthUsername`

Basic Auth username used to connect to remote_write endpoint

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

## `services.vmagent.remoteWrite.url`

Endpoint for prometheus compatible remote_write

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/vmagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmagent.nix)

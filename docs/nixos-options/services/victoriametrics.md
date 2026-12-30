---
title: "services.victoriametrics"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.victoriametrics"
license: "MIT"
options: 10
---

# services.victoriametrics

## `services.victoriametrics.enable`

Whether to enable VictoriaMetrics in single-node mode.

VictoriaMetrics is a fast, cost-effective and scalable monitoring solution and time series database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.package`

The victoriametrics package to use.

**Type:** `package`

**Default:**

```nix
pkgs.victoriametrics
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.basicAuthPasswordFile`

File that contains the Basic Auth password used to protect VictoriaMetrics instance by authorization

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.basicAuthUsername`

Basic Auth username used to protect VictoriaMetrics instance by authorization

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.checkConfig`

Check configuration.

If you use credentials stored in external files (`environmentFile`, etc), they will not be visible and it will report errors, despite a correct configuration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.extraOptions`

Extra options to pass to VictoriaMetrics. See the docs: <https://docs.victoriametrics.com/single-server-victoriametrics/#list-of-command-line-flags> or `victoriametrics -help` for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-loggerLevel=WARN"
]
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.listenAddress`

TCP address to listen for incoming http requests.

**Type:** `string`

**Default:**

```nix
":8428"
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.prometheusConfig`

Config for prometheus style metrics. See the docs: <https://docs.victoriametrics.com/vmagent/#how-to-collect-metrics-in-prometheus-format> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  scrape_configs = [
    {
      job_name = "postgres-exporter";
      metrics_path = "/metrics";
      static_configs = [
        {
          targets = ["1.2.3.4:9187"];
          labels.type = "database";
        }
      ];
    }
    {
      job_name = "node-exporter";
      metrics_path = "/metrics";
      static_configs = [
        {
          targets = ["1.2.3.4:9100"];
          labels.type = "node";
        }
        {
          targets = ["5.6.7.8:9100"];
          labels.type = "node";
        }
      ];
    }
  ];
}
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.retentionPeriod`

How long to retain samples in storage. The minimum retentionPeriod is 24h or 1d. See also -retentionFilter The following optional suffixes are supported: s (second), h (hour), d (day), w (week), y (year). If suffix isn't set, then the duration is counted in months (default 1)

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"15d"
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

## `services.victoriametrics.stateDir`

Directory below `/var/lib` to store VictoriaMetrics metrics data. This directory will be created automatically using systemd's StateDirectory mechanism.

**Type:** `string`

**Default:**

```nix
"victoriametrics"
```

**Declared in:** [nixos/modules/services/databases/victoriametrics.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victoriametrics.nix)

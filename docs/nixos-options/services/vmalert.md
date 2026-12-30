---
title: "services.vmalert"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vmalert"
license: "MIT"
options: 8
---

# services.vmalert

## `services.vmalert.package`

The victoriametrics package to use.

**Type:** `package`

**Default:**

```nix
pkgs.victoriametrics
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

## `services.vmalert.instances`

Define multiple instances of vmalert.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

## `services.vmalert.instances.<name>.enable`

Wether to enable VictoriaMetrics's `vmalert`.

`vmalert` evaluates alerting and recording rules against a data source, sends notifications via Alertmanager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

## `services.vmalert.instances.<name>.rules`

A list of the given alerting or recording rules against configured `"datasource.url"` compatible with Prometheus HTTP API for `vmalert` to execute. Refer to <https://github.com/VictoriaMetrics/VictoriaMetrics/blob/master/app/vmalert/README.md#rules> for details on supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  group = [
    {
      name = "TestGroup";
      rules = [
        {
          alert = "ExampleAlertAlwaysFiring";
          expr = ''
            sum by(job)
            (up == 1)
          '';
        }
      ];
    }
  ];
}
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

## `services.vmalert.instances.<name>.settings`

`vmalert` configuration, passed via command line flags. Refer to <https://github.com/VictoriaMetrics/VictoriaMetrics/blob/master/app/vmalert/README.md#configuration> for details on supported values.

**Type:** `open submodule of attribute set of (boolean or signed integer or absolute path or string or list of (boolean or signed integer or absolute path or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "datasource.disableKeepAlive" = true;
  "datasource.showURL" = false;
  "datasource.url" = "http://localhost:8428";
  rule = [
    "http://<some-server-addr>/path/to/rules"
    "dir/*.yaml"
  ];
}
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

## `services.vmalert.instances.<name>.settings."datasource.url"`

Datasource compatible with Prometheus HTTP API.

**Type:** `non-empty string`

**Example:**

```nix
"http://localhost:8428"
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

## `services.vmalert.instances.<name>.settings."notifier.url"`

Prometheus Alertmanager URL. List all Alertmanager URLs if it runs in the cluster mode to ensure high availability.

**Type:** `list of non-empty string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "http://127.0.0.1:9093"
]
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

## `services.vmalert.instances.<name>.settings.rule`

Path to the files with alerting and/or recording rules.

> **Note:** Consider using the [`services.vmalert.instances.<name>.rules`](#servicesvmalertinstancesnamerules) option as a convenient alternative for declaring rules directly in the `nix` language.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/vmalert.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vmalert.nix)

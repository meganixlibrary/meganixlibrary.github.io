---
title: "services.netdata"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.netdata"
license: "MIT"
options: 15
---

# services.netdata

## `services.netdata.enable`

Whether to enable Netdata.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.enableAnalyticsReporting`

Enable reporting of anonymous usage statistics to Netdata Inc. via either Google Analytics (in versions prior to 1.29.4), or Netdata Inc.'s self-hosted PostHog (in versions 1.29.4 and later). See: <https://learn.netdata.cloud/docs/agent/anonymous-statistics>

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.package`

The netdata package to use.

**Type:** `package`

**Default:**

```nix
pkgs.netdata
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.claimTokenFile`

If set, automatically registers the agent using the given claim token file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.config`

Configuration for `netdata.conf` as Nix attributes, cannot be combined with `configText`.

**Type:** `attribute set of (attribute set)`

**Default:**

```nix
{ }
```

**Example:**

```nix
global = {
  "debug log" = "syslog";
  "access log" = "syslog";
  "error log" = "syslog";
};
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.configDir`

Complete netdata config directory except `netdata.conf`. The default configuration is merged with changes defined in this option.

Each top-level attribute denotes a path in the configuration directory as in `environment.etc`.

Its value is the absolute path and must be readable by netdata. Cannot be combined with `configText`.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
"health_alarm_notify.conf" = pkgs.writeText "health_alarm_notify.conf" ''
  sendmail="/path/to/sendmail"
'';
"health.d" = "/run/secrets/netdata/health.d";
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.configText`

Verbatim netdata.conf, cannot be combined with config.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  [global]
  debug log = syslog
  access log = syslog
  error log = syslog
''
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.deadlineBeforeStopSec`

In order to detect when netdata is misbehaving, we run a concurrent task pinging netdata (wait-for-netdata-up) in the systemd unit.

If after a while, this task does not succeed, we stop the unit and mark it as failed.

You can control this deadline in seconds with this option, it's useful to bump it if you have (1) a lot of data (2) doing upgrades (3) have low IOPS/throughput.

**Type:** `signed integer`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.extraNdsudoPackages`

Extra packages to add to `PATH` to make available to `ndsudo`.

> **Warning:** `ndsudo` has SUID privileges, be careful what packages you list here.

> **Note:** `cfg.package` must be built with `withNdsudo = true`

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.smartmontools
  pkgs.nvme-cli
]
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.extraPluginPaths`

Extra paths to add to the netdata global "plugins directory" option. Useful for when you want to include your own collection scripts.

Details about writing a custom netdata plugin are available at: <https://docs.netdata.cloud/collectors/plugins.d/>

Cannot be combined with configText.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "/path/to/plugins.d" ]
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.group`

Group under which netdata runs.

**Type:** `string`

**Default:**

```nix
"netdata"
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.python.enable`

Whether to enable python-based plugins

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.python.extraPackages`

Extra python packages available at runtime to enable additional python plugins.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
ps: []
```

**Example:**

```nix
ps: [
  ps.psycopg2
  ps.docker
  ps.dnspython
]
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.python.recommendedPythonPackages`

Whether to enable a set of recommended Python plugins by installing extra Python packages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

## `services.netdata.user`

User account under which netdata runs.

**Type:** `string`

**Default:**

```nix
"netdata"
```

**Declared in:** [nixos/modules/services/monitoring/netdata.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/netdata.nix)

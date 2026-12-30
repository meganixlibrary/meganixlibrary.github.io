---
title: "services.prometheus.exporters.unpoller"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.exporters.unpoller"
license: "MIT"
options: 32
part_of: "services/prometheus/exporters.md"
---

# services.prometheus.exporters.unpoller

## `services.prometheus.exporters.unpoller.enable`

Whether to enable the prometheus unpoller exporter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.controllers`

List of Unifi controllers to poll. Use defaults if empty.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.controllers.*.hash_pii`

Hash, with md5, client names and MAC addresses. This attempts to protect personally identifiable information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.pass`

Path of a file containing the password for the unifi service user. This file needs to be readable by the unifi-poller user.

**Type:** `absolute path`

**Default:**

```nix
unpoller-unifi-default.password
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.save_alarms`

Collect and save data from UniFi alarms to influxdb and Loki.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.save_anomalies`

Collect and save data from UniFi anomalies to influxdb and Loki.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.save_dpi`

Collect and save data from deep packet inspection. Adds around 150 data points and impacts performance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.save_events`

Collect and save data from UniFi events to influxdb and Loki.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.save_ids`

Collect and save data from the intrusion detection system to influxdb and Loki.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.save_sites`

Collect and save site data.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.sites`

List of site names for which statistics should be exported. Or the string "default" for the default site or the string "all" for all sites.

**Type:** `one of "default", "all" or list of string`

**Default:**

```nix
"all"
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.url`

URL of the Unifi controller.

**Type:** `string`

**Default:**

```nix
"https://unifi:8443"
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.user`

Unifi service user name.

**Type:** `string`

**Default:**

```nix
"unifi"
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.controllers.*.verify_ssl`

Verify the Unifi controller's certificate.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/unpoller.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/unpoller.nix)

## `services.prometheus.exporters.unpoller.extraFlags`

Extra commandline options to pass to the unpoller exporter.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.firewallFilter`

Specify a filter for iptables to use when [`services.prometheus.exporters.unpoller.openFirewall`](#servicesprometheusexportersunpolleropenfirewall) is true. It is used as `ip46tables -I nixos-fw firewallFilter -j nixos-fw-accept`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"-i eth0 -p tcp -m tcp --dport 9130"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.firewallRules`

Specify rules for nftables to add to the input chain when [`services.prometheus.exporters.unpoller.openFirewall`](#servicesprometheusexportersunpolleropenfirewall) is true.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
iifname "eth0" tcp dport 9130 counter accept
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.group`

Group under which the unpoller exporter shall be run.

**Type:** `string`

**Default:**

```nix
"unpoller-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.listenAddress`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.log.debug`

Whether to enable debug logging including line numbers, high resolution timestamps, per-device logs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.log.prometheusErrors`

Whether to enable emitting errors to prometheus.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.log.quiet`

Whether to enable startup and error logs only.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.loki.interval`

How often the events are polled and pushed to Loki.

**Type:** `string`

**Default:**

```nix
"2m"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.loki.pass`

Path of a file containing the password for Loki. This file needs to be readable by the unifi-poller user.

**Type:** `absolute path`

**Default:**

```nix
"unpoller-influxdb-default.password"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.loki.tenant_id`

Tenant ID to use in Loki.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.loki.timeout`

Should be increased in case of timeout errors.

**Type:** `string`

**Default:**

```nix
"10s"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.loki.url`

URL of the Loki host.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.loki.user`

Username for Loki.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.loki.verify_ssl`

Verify Loki's certificate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.openFirewall`

Open port in firewall for incoming connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9130
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.unpoller.user`

User name under which the unpoller exporter shall be run.

**Type:** `string`

**Default:**

```nix
"unpoller-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

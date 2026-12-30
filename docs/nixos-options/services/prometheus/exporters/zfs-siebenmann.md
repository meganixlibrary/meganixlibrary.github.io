---
title: "services.prometheus.exporters.zfs-siebenmann"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.exporters.zfs-siebenmann"
license: "MIT"
options: 12
part_of: "services/prometheus/exporters.md"
---

# services.prometheus.exporters.zfs-siebenmann

## `services.prometheus.exporters.zfs-siebenmann.enable`

Whether to enable the prometheus zfs-siebenmann exporter.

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

## `services.prometheus.exporters.zfs-siebenmann.depth`

Depth of the vdev tree to report on. 0 is the pool, 1 is top level vdevs, 2 is devices too.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.extraFlags`

Extra commandline options to pass to the zfs-siebenmann exporter.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.firewallFilter`

Specify a filter for iptables to use when [`services.prometheus.exporters.zfs-siebenmann.openFirewall`](#servicesprometheusexporterszfs-siebenmannopenfirewall) is true. It is used as `ip46tables -I nixos-fw firewallFilter -j nixos-fw-accept`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"-i eth0 -p tcp -m tcp --dport 9700"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.firewallRules`

Specify rules for nftables to add to the input chain when [`services.prometheus.exporters.zfs-siebenmann.openFirewall`](#servicesprometheusexporterszfs-siebenmannopenfirewall) is true.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
iifname "eth0" tcp dport 9700 counter accept
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.fullPath`

Report the full path of disks.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.group`

Group under which the zfs-siebenmann exporter shall be run.

**Type:** `string`

**Default:**

```nix
"zfs-siebenmann-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.listenAddress`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.openFirewall`

Open port in firewall for incoming connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.pools`

Name of the pool(s) to collect, repeat for multiple pools (default: all pools).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9700
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.zfs-siebenmann.user`

User name under which the zfs-siebenmann exporter shall be run.

**Type:** `string`

**Default:**

```nix
"zfs-siebenmann-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

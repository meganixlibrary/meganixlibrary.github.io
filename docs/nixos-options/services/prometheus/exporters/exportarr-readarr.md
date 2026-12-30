---
title: "services.prometheus.exporters.exportarr-readarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.exporters.exportarr-readarr"
license: "MIT"
options: 13
part_of: "services/prometheus/exporters.md"
---

# services.prometheus.exporters.exportarr-readarr

## `services.prometheus.exporters.exportarr-readarr.enable`

Whether to enable the prometheus exportarr-readarr exporter.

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

## `services.prometheus.exporters.exportarr-readarr.package`

The exportarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.exportarr
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.apiKeyFile`

File containing the api-key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.environment`

See [the configuration guide](https://github.com/onedr0p/exportarr#configuration) for available options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PROWLARR__BACKFILL = true;
}
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.extraFlags`

Extra commandline options to pass to the exportarr-readarr exporter.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.firewallFilter`

Specify a filter for iptables to use when [`services.prometheus.exporters.exportarr-readarr.openFirewall`](#servicesprometheusexportersexportarr-readarropenfirewall) is true. It is used as `ip46tables -I nixos-fw firewallFilter -j nixos-fw-accept`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"-i eth0 -p tcp -m tcp --dport 9708"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.firewallRules`

Specify rules for nftables to add to the input chain when [`services.prometheus.exporters.exportarr-readarr.openFirewall`](#servicesprometheusexportersexportarr-readarropenfirewall) is true.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
iifname "eth0" tcp dport 9708 counter accept
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.group`

Group under which the exportarr-readarr exporter shall be run.

**Type:** `string`

**Default:**

```nix
"exportarr-readarr-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.listenAddress`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.openFirewall`

Open port in firewall for incoming connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9708
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.url`

The full URL to Sonarr, Radarr, or Lidarr.

**Type:** `string`

**Default:**

```nix
"http://127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.exportarr-readarr.user`

User name under which the exportarr-readarr exporter shall be run.

**Type:** `string`

**Default:**

```nix
"exportarr-readarr-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

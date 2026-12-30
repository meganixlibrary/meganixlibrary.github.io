---
title: "services.prometheus.exporters.elasticsearch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.exporters.elasticsearch"
license: "MIT"
options: 12
part_of: "services/prometheus/exporters.md"
---

# services.prometheus.exporters.elasticsearch

## `services.prometheus.exporters.elasticsearch.enable`

Whether to enable the prometheus elasticsearch exporter.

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

## `services.prometheus.exporters.elasticsearch.package`

The prometheus-elasticsearch-exporter package to use.

**Type:** `package`

**Default:**

```nix
pkgs.prometheus-elasticsearch-exporter
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.environmentFile`

Path to an environment file, as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html), used to pass credentials to the exporter without exposing them in the process arguments. It should contain either `ES_USERNAME` and `ES_PASSWORD`, or `ES_API_KEY`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/elasticsearch-exporter.env"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.extraFlags`

Extra commandline options to pass to the elasticsearch exporter.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.firewallFilter`

Specify a filter for iptables to use when [`services.prometheus.exporters.elasticsearch.openFirewall`](#servicesprometheusexporterselasticsearchopenfirewall) is true. It is used as `ip46tables -I nixos-fw firewallFilter -j nixos-fw-accept`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"-i eth0 -p tcp -m tcp --dport 9114"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.firewallRules`

Specify rules for nftables to add to the input chain when [`services.prometheus.exporters.elasticsearch.openFirewall`](#servicesprometheusexporterselasticsearchopenfirewall) is true.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
iifname "eth0" tcp dport 9114 counter accept
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.group`

Group under which the elasticsearch exporter shall be run.

**Type:** `string`

**Default:**

```nix
"elasticsearch-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.listenAddress`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.openFirewall`

Open port in firewall for incoming connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9114
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.url`

URI of the Elasticsearch (or OpenSearch) node to scrape, passed as `--es.uri`. Any credentials embedded here are overridden by the `ES_USERNAME`/`ES_PASSWORD` or `ES_API_KEY` environment variables when `environmentFile` is set.

**Type:** `string`

**Default:**

```nix
"http://localhost:9200"
```

**Example:**

```nix
"https://localhost:9200"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.elasticsearch.user`

User name under which the elasticsearch exporter shall be run.

**Type:** `string`

**Default:**

```nix
"elasticsearch-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

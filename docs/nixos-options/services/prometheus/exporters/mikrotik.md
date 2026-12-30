---
title: "services.prometheus.exporters.mikrotik"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prometheus.exporters.mikrotik"
license: "MIT"
options: 11
part_of: "services/prometheus/exporters.md"
---

# services.prometheus.exporters.mikrotik

## `services.prometheus.exporters.mikrotik.enable`

Whether to enable the prometheus mikrotik exporter.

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

## `services.prometheus.exporters.mikrotik.configFile`

Path to a mikrotik exporter configuration file. Mutually exclusive with `configuration` option.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./mikrotik.yml
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.configuration`

Mikrotik exporter configuration as nix attribute set. Mutually exclusive with `configFile` option.

See <https://github.com/nshttpd/mikrotik-exporter/blob/master/README.md> for the description of the configuration file format.

**Type:** `null or (attribute set)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  devices = [
    {
      name = "my_router";
      address = "10.10.0.1";
      user = "prometheus";
      password = "changeme";
    }
  ];
  features = {
    bgp = true;
    dhcp = true;
    routes = true;
    optics = true;
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.extraFlags`

Extra commandline options to pass to the mikrotik exporter.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.firewallFilter`

Specify a filter for iptables to use when [`services.prometheus.exporters.mikrotik.openFirewall`](#servicesprometheusexportersmikrotikopenfirewall) is true. It is used as `ip46tables -I nixos-fw firewallFilter -j nixos-fw-accept`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"-i eth0 -p tcp -m tcp --dport 9436"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.firewallRules`

Specify rules for nftables to add to the input chain when [`services.prometheus.exporters.mikrotik.openFirewall`](#servicesprometheusexportersmikrotikopenfirewall) is true.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
iifname "eth0" tcp dport 9436 counter accept
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.group`

Group under which the mikrotik exporter shall be run.

**Type:** `string`

**Default:**

```nix
"mikrotik-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.listenAddress`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.openFirewall`

Open port in firewall for incoming connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9436
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

## `services.prometheus.exporters.mikrotik.user`

User name under which the mikrotik exporter shall be run.

**Type:** `string`

**Default:**

```nix
"mikrotik-exporter"
```

**Declared in:** [nixos/modules/services/monitoring/prometheus/exporters.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/prometheus/exporters.nix)

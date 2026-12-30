---
title: "services.fastnetmon-advanced"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fastnetmon-advanced"
license: "MIT"
options: 6
---

# services.fastnetmon-advanced

## `services.fastnetmon-advanced.enable`

Whether to enable the fastnetmon-advanced DDoS Protection daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/fastnetmon-advanced.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fastnetmon-advanced.nix)

## `services.fastnetmon-advanced.enableAdvancedTrafficPersistence`

Store historical flow data in clickhouse

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/fastnetmon-advanced.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fastnetmon-advanced.nix)

## `services.fastnetmon-advanced.bgpPeers`

BGP Peers to declaratively load into FastNetMon Advanced

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/fastnetmon-advanced.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fastnetmon-advanced.nix)

## `services.fastnetmon-advanced.hostgroups`

Hostgroups to declaratively load into FastNetMon Advanced

**Type:** `attribute set of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/fastnetmon-advanced.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fastnetmon-advanced.nix)

## `services.fastnetmon-advanced.settings`

Extra configuration options to declaratively load into FastNetMon Advanced.

See the [FastNetMon Advanced Configuration options reference](https://fastnetmon.com/docs-fnm-advanced/fastnetmon-advanced-configuration-options/) for more details.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  networks_list = [ "192.0.2.0/24" ];
  gobgp = true;
  gobgp_flow_spec_announces = true;
}
```

**Declared in:** [nixos/modules/services/networking/fastnetmon-advanced.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fastnetmon-advanced.nix)

## `services.fastnetmon-advanced.traffic_db.settings`

Additional settings for /etc/fastnetmon/traffic_db.conf

**Type:** `YAML 1.1 value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/fastnetmon-advanced.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/fastnetmon-advanced.nix)

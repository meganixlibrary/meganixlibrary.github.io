---
title: "services.corerad"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.corerad"
license: "MIT"
options: 4
---

# services.corerad

## `services.corerad.enable`

Whether to enable CoreRAD IPv6 NDP RA daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/corerad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/corerad.nix)

## `services.corerad.package`

The corerad package to use.

**Type:** `package`

**Default:**

```nix
pkgs.corerad
```

**Declared in:** [nixos/modules/services/networking/corerad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/corerad.nix)

## `services.corerad.configFile`

Path to CoreRAD TOML configuration file.

**Type:** `absolute path`

**Example:**

```nix
"${pkgs.corerad}/etc/corerad/corerad.toml"
```

**Declared in:** [nixos/modules/services/networking/corerad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/corerad.nix)

## `services.corerad.settings`

Configuration for CoreRAD, see <https://github.com/mdlayher/corerad/blob/main/internal/config/reference.toml> for supported values. Ignored if configFile is set.

**Type:** `TOML value`

**Example:**

```nix
{
  interfaces = [
    # eth0 is an upstream interface monitoring for IPv6 router advertisements.
    {
      name = "eth0";
      monitor = true;
    }
    # eth1 is a downstream interface advertising IPv6 prefixes for SLAAC.
    {
      name = "eth1";
      advertise = true;
      prefix = [{ prefix = "::/64"; }];
    }
  ];
  # Optionally enable Prometheus metrics.
  debug = {
    address = "localhost:9430";
    prometheus = true;
  };
}
```

**Declared in:** [nixos/modules/services/networking/corerad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/corerad.nix)

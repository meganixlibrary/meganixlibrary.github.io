---
title: "services.radvd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.radvd"
license: "MIT"
options: 4
---

# services.radvd

## `services.radvd.enable`

Whether to enable the Router Advertisement Daemon (`radvd`), which provides link-local advertisements of IPv6 router addresses and prefixes using the Neighbor Discovery Protocol (NDP). This enables stateless address autoconfiguration in IPv6 clients on the network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/radvd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radvd.nix)

## `services.radvd.package`

The radvd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radvd
```

**Declared in:** [nixos/modules/services/networking/radvd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radvd.nix)

## `services.radvd.config`

The contents of the radvd configuration file.

**Type:** `strings concatenated with "\n"`

**Example:**

```nix
''
  interface eth0 {
    AdvSendAdvert on;
    prefix 2001:db8:1234:5678::/64 { };
  };
''
```

**Declared in:** [nixos/modules/services/networking/radvd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radvd.nix)

## `services.radvd.debugLevel`

The debugging level is an integer in the range from 1 to 5, from quiet to very verbose. A debugging level of 0 completely turns off debugging.

**Type:** `integer between 0 and 5 (both inclusive)`

**Default:**

```nix
0
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/networking/radvd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/radvd.nix)

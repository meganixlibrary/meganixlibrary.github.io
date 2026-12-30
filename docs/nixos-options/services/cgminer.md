---
title: "services.cgminer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cgminer"
license: "MIT"
options: 6
---

# services.cgminer

## `services.cgminer.enable`

Whether to enable cgminer, an ASIC/FPGA/GPU miner for bitcoin and litecoin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/cgminer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cgminer.nix)

## `services.cgminer.package`

The cgminer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cgminer
```

**Declared in:** [nixos/modules/services/misc/cgminer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cgminer.nix)

## `services.cgminer.config`

Additional config

**Type:** `attribute set of (boolean or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  auto-fan = true;
  auto-gpu = true;
  expiry = 120;
  failover-only = true;
  gpu-threads = 2;
  log = 5;
  queue = 1;
  scan-time = 60;
  temp-histeresys = 3;
}
```

**Declared in:** [nixos/modules/services/misc/cgminer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cgminer.nix)

## `services.cgminer.hardware`

List of config options for every GPU

**Type:** `list of attribute set of (string or signed integer)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    gpu-engine = "0-985";
    gpu-fan = "0-85";
    gpu-memclock = 860;
    gpu-powertune = 20;
    intensity = 9;
    temp-cutoff = 95;
    temp-overheat = 85;
    temp-target = 75;
  }
  {
    gpu-engine = "0-950";
    gpu-fan = "0-85";
    gpu-memclock = 825;
    gpu-powertune = 20;
    intensity = 9;
    temp-cutoff = 95;
    temp-overheat = 85;
    temp-target = 75;
  }
]
```

**Declared in:** [nixos/modules/services/misc/cgminer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cgminer.nix)

## `services.cgminer.pools`

List of pools where to mine

**Type:** `list of attribute set of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    password = "X";
    url = "http://p2pool.org:9332";
    username = "17EUZxTvs9uRmPsjPZSYUU3zCz9iwstudk";
  }
]
```

**Declared in:** [nixos/modules/services/misc/cgminer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cgminer.nix)

## `services.cgminer.user`

User account under which cgminer runs

**Type:** `string`

**Default:**

```nix
"cgminer"
```

**Declared in:** [nixos/modules/services/misc/cgminer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/cgminer.nix)

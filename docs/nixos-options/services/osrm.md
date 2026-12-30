---
title: "services.osrm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.osrm"
license: "MIT"
options: 7
---

# services.osrm

## `services.osrm.enable`

Enable the OSRM service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/osrm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/osrm.nix)

## `services.osrm.address`

IP address on which the web server will listen.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/osrm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/osrm.nix)

## `services.osrm.algorithm`

Algorithm to use for the data. Must be one of CH, CoreCH, MLD

**Type:** `one of "CH", "CoreCH", "MLD"`

**Default:**

```nix
"MLD"
```

**Declared in:** [nixos/modules/services/misc/osrm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/osrm.nix)

## `services.osrm.dataFile`

Data file location

**Type:** `absolute path`

**Example:**

```nix
"/var/lib/osrm/berlin-latest.osrm"
```

**Declared in:** [nixos/modules/services/misc/osrm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/osrm.nix)

## `services.osrm.extraFlags`

Extra command line arguments passed to osrm-routed

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--max-table-size 1000"
  "--max-matching-size 1000"
]
```

**Declared in:** [nixos/modules/services/misc/osrm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/osrm.nix)

## `services.osrm.port`

Port on which the web server will run.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/misc/osrm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/osrm.nix)

## `services.osrm.threads`

Number of threads to use.

**Type:** `signed integer`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/misc/osrm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/osrm.nix)

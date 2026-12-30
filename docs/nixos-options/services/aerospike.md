---
title: "services.aerospike"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.aerospike"
license: "MIT"
options: 5
---

# services.aerospike

## `services.aerospike.enable`

Whether to enable Aerospike server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/aerospike.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/aerospike.nix)

## `services.aerospike.package`

The aerospike package to use.

**Type:** `package`

**Default:**

```nix
pkgs.aerospike
```

**Declared in:** [nixos/modules/services/databases/aerospike.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/aerospike.nix)

## `services.aerospike.extraConfig`

Extra configuration

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  namespace test {
    replication-factor 2
    memory-size 4G
    default-ttl 30d
    storage-engine memory
  }
''
```

**Declared in:** [nixos/modules/services/databases/aerospike.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/aerospike.nix)

## `services.aerospike.networkConfig`

network section of configuration file

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  service {
    address any
    port 3000
  }
  
  heartbeat {
    address any
    mode mesh
    port 3002
    interval 150
    timeout 10
  }
  
  fabric {
    address any
    port 3001
  }
  
  info {
    address any
    port 3003
  }
''
```

**Declared in:** [nixos/modules/services/databases/aerospike.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/aerospike.nix)

## `services.aerospike.workDir`

Location where Aerospike stores its files

**Type:** `string`

**Default:**

```nix
"/var/lib/aerospike"
```

**Declared in:** [nixos/modules/services/databases/aerospike.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/aerospike.nix)

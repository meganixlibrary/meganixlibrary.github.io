---
title: "services.dockerRegistry"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dockerRegistry"
license: "MIT"
options: 14
---

# services.dockerRegistry

## `services.dockerRegistry.enable`

Whether to enable Docker Registry.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.enableDelete`

Enable delete for manifests and blobs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.enableGarbageCollect`

Whether to enable garbage collect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.enableRedisCache`

Whether to enable redis as blob cache.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.package`

The distribution package to use.

**Type:** `package`

**Default:**

```nix
pkgs.distribution
```

**Example:**

```nix
gitlab-container-registry
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.configFile`

Path to CNCF distribution config file.

Setting this option will override any configuration applied by the extraConfig option.

**Type:** `absolute path`

**Default:**

```nix
pkgs.writeText "docker-registry-config.yml" "# my custom docker-registry-config.yml ..."
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.extraConfig`

Docker extra registry configuration.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  log.level = "debug";
}
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.garbageCollectDates`

Specification (in the format described by [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html)) of the time at which the garbage collect will occur.

**Type:** `string`

**Default:**

```nix
"daily"
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.listenAddress`

Docker registry host or ip to bind to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.openFirewall`

Opens the port used by the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.port`

Docker registry port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.redisPassword`

Set redis password.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.redisUrl`

Set redis host and port.

**Type:** `string`

**Default:**

```nix
"localhost:6379"
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

## `services.dockerRegistry.storagePath`

Docker registry storage path for the filesystem storage backend. Set to null to configure another backend via extraConfig.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/docker-registry"
```

**Declared in:** [nixos/modules/services/misc/docker-registry.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/docker-registry.nix)

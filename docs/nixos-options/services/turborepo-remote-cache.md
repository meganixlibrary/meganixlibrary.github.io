---
title: "services.turborepo-remote-cache"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.turborepo-remote-cache"
license: "MIT"
options: 5
---

# services.turborepo-remote-cache

## `services.turborepo-remote-cache.enable`

Enables the daemon for `turborepo-remote-cache`, an open source implementation of the Turborepo custom remote cache server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/turborepo-remote-cache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/turborepo-remote-cache.nix)

## `services.turborepo-remote-cache.package`

The turborepo-remote-cache package to use.

**Type:** `package`

**Default:**

```nix
pkgs.turborepo-remote-cache
```

**Declared in:** [nixos/modules/services/development/turborepo-remote-cache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/turborepo-remote-cache.nix)

## `services.turborepo-remote-cache.environment`

Environment variables to set.

Turborepo-remote-cache is configured through the use of environment variables. The available configuration options can be found in the [documentation](https://ducktors.github.io/turborepo-remote-cache/environment-variables.html).

Note that all environment variables set through this configuration parameter will be readable by anyone with access to the host machine. Therefore, sensitive information like `TURBO_TOKEN` should never be set using this configuration option, but should instead use [`services.turborepo-remote-cache.environmentFile`](#servicesturborepo-remote-cacheenvironmentfile). See the documentation for that option for more information.

Any environment variables specified in the [`services.turborepo-remote-cache.environmentFile`](#servicesturborepo-remote-cacheenvironmentfile) will supersede environment variables specified in this option.

**Type:** `attribute set of (null or boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  NODE_ENV = "production";
  PORT = 8080;
}
```

**Declared in:** [nixos/modules/services/development/turborepo-remote-cache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/turborepo-remote-cache.nix)

## `services.turborepo-remote-cache.environmentFile`

Additional environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets like `TURBO_TOKEN` may be passed to the service without making them readable to everyone with access to systemctl by using this configuration parameter.

Note that this file needs to be available on the host on which `turborepo-remote-cache` is running.

See the [documentation](https://ducktors.github.io/turborepo-remote-cache/environment-variables.html) and the [`services.turborepo-remote-cache.environment`](#servicesturborepo-remote-cacheenvironment) configuration parameter for further options.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/turborepo-remote-cache.env"
```

**Declared in:** [nixos/modules/services/development/turborepo-remote-cache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/turborepo-remote-cache.nix)

## `services.turborepo-remote-cache.openFirewall`

Open ports in the firewall for turborepo-remote-cache daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/turborepo-remote-cache.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/turborepo-remote-cache.nix)

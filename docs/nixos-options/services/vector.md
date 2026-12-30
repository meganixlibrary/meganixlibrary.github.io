---
title: "services.vector"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vector"
license: "MIT"
options: 6
---

# services.vector

## `services.vector.enable`

Whether to enable Vector, a high-performance observability data pipeline.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/vector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/vector.nix)

## `services.vector.package`

The vector package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vector
```

**Declared in:** [nixos/modules/services/logging/vector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/vector.nix)

## `services.vector.gracefulShutdownLimitSecs`

Set the duration in seconds to wait for graceful shutdown after SIGINT or SIGTERM are received. After the duration has passed, Vector will force shutdown.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
60
```

**Declared in:** [nixos/modules/services/logging/vector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/vector.nix)

## `services.vector.journaldAccess`

Enable Vector to access journald.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/logging/vector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/vector.nix)

## `services.vector.settings`

Specify the configuration for Vector in Nix.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/logging/vector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/vector.nix)

## `services.vector.validateConfig`

Enable the checking of the vector config during build time. This should be disabled when interpolating environment variables.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/logging/vector.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/logging/vector.nix)

---
title: "services.workout-tracker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.workout-tracker"
license: "MIT"
options: 6
---

# services.workout-tracker

## `services.workout-tracker.enable`

Whether to enable workout tracking web application for personal use (or family, friends), geared towards running and other GPX-based activities.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/workout-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/workout-tracker.nix)

## `services.workout-tracker.package`

The workout-tracker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.workout-tracker
```

**Declared in:** [nixos/modules/services/misc/workout-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/workout-tracker.nix)

## `services.workout-tracker.address`

Web interface address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/workout-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/workout-tracker.nix)

## `services.workout-tracker.environmentFile`

An environment file as defined in [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html).

Secrets like `WT_JWT_ENCRYPTION_KEY` may be passed to the service without adding them to the world-readable Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/workout-tracker.env"
```

**Declared in:** [nixos/modules/services/misc/workout-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/workout-tracker.nix)

## `services.workout-tracker.port`

Web interface port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/workout-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/workout-tracker.nix)

## `services.workout-tracker.settings`

Extra config options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  WT_DATABASE_DRIVER = "sqlite";
  WT_DEBUG = "false";
  WT_DSN = "./database.db";
  WT_LOGGING = "true";
}
```

**Declared in:** [nixos/modules/services/misc/workout-tracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/workout-tracker.nix)

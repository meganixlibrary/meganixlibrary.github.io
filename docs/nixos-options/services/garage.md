---
title: "services.garage"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.garage"
license: "MIT"
options: 8
---

# services.garage

## `services.garage.enable`

Whether to enable Garage Object Storage (S3 compatible).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

## `services.garage.package`

The garage package to use. Needs to be set explicitly. If you are upgrading between major versions, please read NixOS and Garage release notes for upgrade instructions.

**Type:** `package`

**Example:**

```nix
garage_2
```

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

## `services.garage.environmentFile`

File containing environment variables to be passed to the Garage server.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

## `services.garage.extraEnvironment`

Extra environment variables to pass to the Garage server.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RUST_BACKTRACE = "yes";
}
```

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

## `services.garage.logLevel`

Garage log level, see <https://garagehq.deuxfleurs.fr/documentation/quick-start/#troubleshooting> for examples.

**Type:** `one of "error", "warn", "info", "debug", "trace"`

**Default:**

```nix
"info"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

## `services.garage.settings`

Garage configuration, see <https://garagehq.deuxfleurs.fr/documentation/reference-manual/configuration/> for reference.

**Type:** `open submodule of (TOML value)`

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

## `services.garage.settings.data_dir`

The directory in which Garage will store the data blocks of objects. This folder can be placed on an HDD. It is possible to have multiple data directories. Refer to <https://garagehq.deuxfleurs.fr/documentation/reference-manual/configuration/#data_dir> for the exact format.

**Type:** `absolute path or list of (attribute set)`

**Default:**

```nix
"/var/lib/garage/data"
```

**Example:**

```nix
[
  {
    capacity = "2T";
    path = "/var/lib/garage/data";
  }
]
```

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

## `services.garage.settings.metadata_dir`

The metadata directory, put this on a fast disk (e.g. SSD) if possible.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/garage/meta"
```

**Declared in:** [nixos/modules/services/web-servers/garage.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/garage.nix)

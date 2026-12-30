---
title: "services.spoolman"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.spoolman"
license: "MIT"
options: 5
---

# services.spoolman

## `services.spoolman.enable`

Whether to enable Spoolman, a filament spool inventory management system..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/spoolman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spoolman.nix)

## `services.spoolman.environment`

Environment variables to be passed to the spoolman service. Refer to https://github.com/Donkie/Spoolman/blob/master/.env.example for details on supported variables.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SPOOLMAN_AUTOMATIC_BACKUP = "TRUE";
  SPOOLMAN_BASE_PATH = "/spoolman";
  SPOOLMAN_CORS_ORIGIN = "https://source1.domain.com,http://source2.domain.com:8080";
  SPOOLMAN_DB_TYPE = "sqlite";
  SPOOLMAN_LOGGING_LEVEL = "DEBUG";
  SPOOLMAN_METRICS_ENABLED = "TRUE";
}
```

**Declared in:** [nixos/modules/services/misc/spoolman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spoolman.nix)

## `services.spoolman.listen`

The IP address to bind the spoolman server to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/spoolman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spoolman.nix)

## `services.spoolman.openFirewall`

Open the appropriate ports in the firewall for spoolman.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/spoolman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spoolman.nix)

## `services.spoolman.port`

TCP port where spoolman web-gui listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7912
```

**Declared in:** [nixos/modules/services/misc/spoolman.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/spoolman.nix)

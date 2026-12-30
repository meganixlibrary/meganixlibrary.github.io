---
title: "services.paisa"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.paisa"
license: "MIT"
options: 10
---

# services.paisa

## `services.paisa.enable`

Whether to enable Paisa personal finance manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.package`

The paisa package to use.

**Type:** `package`

**Default:**

```nix
pkgs.paisa
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.host`

Host bind IP address.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.mutableSettings`

Allow changes made on the web interface to persist between service restarts.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.openFirewall`

Open ports in the firewall for the Paisa web server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.port`

Port to serve Paisa on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7500
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.settings`

Paisa configuration. Please refer to <https://paisa.fyi/reference/config/> for details.

On start and if `mutableSettings` is `true`, these options are merged into the configuration file on start, taking precedence over configuration changes made on the web interface.

**Type:** `null or (open submodule of (YAML 1.1 value))`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.settings.dataDir`

Path to paisa data directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/paisa/"
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.settings.dbFile`

Filename of the Paisa database.

**Type:** `string`

**Default:**

```nix
"paisa.sqlite3"
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

## `services.paisa.settings.journalFile`

Filename of the main journal / ledger file.

**Type:** `string`

**Default:**

```nix
"main.ledger"
```

**Declared in:** [nixos/modules/services/misc/paisa.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/paisa.nix)

---
title: "services.mollysocket"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mollysocket"
license: "MIT"
options: 8
---

# services.mollysocket

## `services.mollysocket.enable`

Whether to enable [MollySocket](https://github.com/mollyim/mollysocket) for getting Signal notifications via UnifiedPush .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

## `services.mollysocket.environmentFile`

Environment file (see [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) "EnvironmentFile=" section for the syntax) passed to the service. This option can be used to safely include secrets in the configuration.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/mollysocket"
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

## `services.mollysocket.logLevel`

Set the `RUST_LOG` environment variable

**Type:** `string`

**Default:**

```nix
"info"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

## `services.mollysocket.settings`

Configuration for MollySocket. Available options are listed [here](https://github.com/mollyim/mollysocket#configuration).

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

## `services.mollysocket.settings.allowed_endpoints`

List of UnifiedPush servers

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Example:**

```nix
[
  "https://ntfy.sh"
]
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

## `services.mollysocket.settings.allowed_uuids`

UUIDs of Signal accounts that may use this server

**Type:** `list of string`

**Default:**

```nix
[
  "*"
]
```

**Example:**

```nix
[
  "abcdef-12345-tuxyz-67890"
]
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

## `services.mollysocket.settings.host`

Listening address of the web server

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

## `services.mollysocket.settings.port`

Listening port of the web server

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8020
```

**Declared in:** [nixos/modules/services/misc/mollysocket.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/mollysocket.nix)

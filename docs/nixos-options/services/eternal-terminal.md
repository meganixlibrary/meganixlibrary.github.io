---
title: "services.eternal-terminal"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.eternal-terminal"
license: "MIT"
options: 6
---

# services.eternal-terminal

## `services.eternal-terminal.enable`

Whether to enable Eternal Terminal server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/eternal-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/eternal-terminal.nix)

## `services.eternal-terminal.logSize`

The maximum log size.

**Type:** `signed integer`

**Default:**

```nix
20971520
```

**Declared in:** [nixos/modules/services/networking/eternal-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/eternal-terminal.nix)

## `services.eternal-terminal.port`

The port the server should listen on. Will use the server's default (2022) if not specified.

Make sure to open this port in the firewall if necessary.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2022
```

**Declared in:** [nixos/modules/services/networking/eternal-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/eternal-terminal.nix)

## `services.eternal-terminal.silent`

If enabled, disables all logging.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/eternal-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/eternal-terminal.nix)

## `services.eternal-terminal.telemetry`

Collects anonymous usage data and crash reports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/eternal-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/eternal-terminal.nix)

## `services.eternal-terminal.verbosity`

The verbosity level (0-9).

**Type:** `one of 0, 1, 2, 3, 4, 5, 6, 7, 8, 9`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/eternal-terminal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/eternal-terminal.nix)

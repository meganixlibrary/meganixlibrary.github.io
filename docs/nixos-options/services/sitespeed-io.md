---
title: "services.sitespeed-io"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sitespeed-io"
license: "MIT"
options: 9
---

# services.sitespeed-io

## `services.sitespeed-io.enable`

Whether to enable Sitespeed.io.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.package`

The sitespeed-io package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sitespeed-io
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.dataDir`

The base sitespeed-io data directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/sitespeed-io"
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.period`

Systemd calendar expression when to run. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.runs`

A list of run configurations. The service will call sitespeed-io once for every run listed here. This lets you examine different websites with different sitespeed-io settings.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.runs.*.extraArgs`

Extra command line arguments to pass to the program.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.runs.*.settings`

Configuration for sitespeed-io, see <https://www.sitespeed.io/documentation/sitespeed.io/configuration/> for available options. The value here will be directly transformed to JSON and passed as `--config` to the program.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.runs.*.urls`

URLs the service should monitor.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

## `services.sitespeed-io.user`

User account under which sitespeed-io runs.

**Type:** `string`

**Default:**

```nix
"sitespeed-io"
```

**Declared in:** [nixos/modules/services/networking/sitespeed-io.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sitespeed-io.nix)

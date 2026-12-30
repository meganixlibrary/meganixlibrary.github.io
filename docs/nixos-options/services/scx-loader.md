---
title: "services.scx-loader"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.scx-loader"
license: "MIT"
options: 5
---

# services.scx-loader

## `services.scx-loader.enable`

Whether to enable SCX-Loader service, a daemon to run sched_ext schedulers, with a D-Bus interface to manage them with `scxctl`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/scheduling/scx-loader.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/scx-loader.nix)

## `services.scx-loader.package`

The scx-loader package to use.

**Type:** `package`

**Default:**

```nix
pkgs.scx-loader
```

**Declared in:** [nixos/modules/services/scheduling/scx-loader.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/scx-loader.nix)

## `services.scx-loader.config`

Configuration for `scx_loader`.

See <https://github.com/sched-ext/scx-loader/blob/main/crates/scx_loader/configuration.md> for the full list of options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/scheduling/scx-loader.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/scx-loader.nix)

## `services.scx-loader.config.default_sched`

Default scheduler that will be started automatically when `scx_loader` starts. If not set or set to an empty string, `scx_loader` will not automatically start any scheduler.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"scx_bpfland"
```

**Declared in:** [nixos/modules/services/scheduling/scx-loader.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/scx-loader.nix)

## `services.scx-loader.schedsPackages`

`scx` package to use. Defaults to `scx.rustscheds`, which includes all currently supported schedulers.

**Type:** `list of package`

**Default:**

```nix
[ pkgs.scx.rustscheds ]
```

**Example:**

```nix
[ pkgs.scx.full ]
```

**Declared in:** [nixos/modules/services/scheduling/scx-loader.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/scx-loader.nix)

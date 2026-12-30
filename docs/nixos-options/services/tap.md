---
title: "services.tap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tap"
license: "MIT"
options: 6
---

# services.tap

## `services.tap.enable`

Whether to enable Tap, ATProtocol firehose sync utility.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/tap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tap.nix)

## `services.tap.package`

The tap package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tap
```

**Declared in:** [nixos/modules/services/networking/tap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tap.nix)

## `services.tap.environmentFiles`

Files to load environment variables from. Use for secrets such as `TAP_ADMIN_PASSWORD` that should not be readable in the Nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/tap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tap.nix)

## `services.tap.settings`

Configuration for Tap as environment variables. See the [README](https://github.com/bluesky-social/indigo/blob/main/cmd/tap/README.md) for all available options.

Secrets such as `settings.TAP_ADMIN_PASSWORD` should be set via `environmentFiles` rather than here, as values set here will be readable in the Nix store.

**Type:** `open submodule of attribute set of (null or boolean or signed integer or floating point number or string)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/tap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tap.nix)

## `services.tap.settings.TAP_BIND`

Address and port the HTTP server will listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:2480"
```

**Declared in:** [nixos/modules/services/networking/tap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tap.nix)

## `services.tap.settings.TAP_DATABASE_URL`

Database connection string. Accepts SQLite (`sqlite://path`) or PostgreSQL (`postgres://...`) connection strings.

**Type:** `string`

**Default:**

```nix
"sqlite:///var/lib/tap/tap.db"
```

**Declared in:** [nixos/modules/services/networking/tap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/tap.nix)

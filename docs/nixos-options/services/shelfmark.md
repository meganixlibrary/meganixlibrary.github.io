---
title: "services.shelfmark"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.shelfmark"
license: "MIT"
options: 8
---

# services.shelfmark

## `services.shelfmark.enable`

Whether to enable Shelfmark, a self-hosted book and audiobook search and download interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

## `services.shelfmark.package`

The shelfmark package to use.

**Type:** `package`

**Default:**

```nix
pkgs.shelfmark
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

## `services.shelfmark.environment`

Environment variables to pass to the Shelfmark service. See <https://github.com/calibrain/shelfmark/blob/main/docs/environment-variables.md> for available options.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  LOG_LEVEL = "DEBUG";
  SEARCH_MODE = "universal";
}
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

## `services.shelfmark.environment.CONFIG_DIR`

Directory for Shelfmark configuration, database, and artwork cache.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/shelfmark"
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

## `services.shelfmark.environment.ENABLE_LOGGING`

Whether to enable file logging. Disabled by default since systemd captures console output via journald.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

## `services.shelfmark.environment.FLASK_HOST`

The IP address to bind the Shelfmark server to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

## `services.shelfmark.environment.FLASK_PORT`

TCP port for the Shelfmark web interface.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8084
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

## `services.shelfmark.openFirewall`

Open the appropriate ports in the firewall for Shelfmark.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/shelfmark.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/shelfmark.nix)

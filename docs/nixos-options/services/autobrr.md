---
title: "services.autobrr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.autobrr"
license: "MIT"
options: 7
---

# services.autobrr

## `services.autobrr.enable`

Whether to enable Autobrr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/autobrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/autobrr.nix)

## `services.autobrr.package`

The autobrr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.autobrr
```

**Declared in:** [nixos/modules/services/misc/autobrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/autobrr.nix)

## `services.autobrr.openFirewall`

Open ports in the firewall for the Autobrr web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/autobrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/autobrr.nix)

## `services.autobrr.settings`

Autobrr configuration options.

Refer to <https://autobrr.com/configuration/autobrr> for a full list.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  logLevel = "DEBUG";
  port = 7654;
}
```

**Declared in:** [nixos/modules/services/misc/autobrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/autobrr.nix)

## `services.autobrr.settings.checkForUpdates`

Whether autobrr needs to check for updates.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/autobrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/autobrr.nix)

## `services.autobrr.settings.host`

The host address autobrr listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/autobrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/autobrr.nix)

## `services.autobrr.settings.port`

The port autobrr listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7474
```

**Declared in:** [nixos/modules/services/misc/autobrr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/autobrr.nix)

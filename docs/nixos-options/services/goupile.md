---
title: "services.goupile"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.goupile"
license: "MIT"
options: 8
---

# services.goupile

## `services.goupile.enable`

Whether to enable Goupile server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

## `services.goupile.enableSandbox`

Enable the sandbox option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

## `services.goupile.package`

The goupile package to use.

**Type:** `package`

**Default:**

```nix
pkgs.goupile
```

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

## `services.goupile.configFile`

The configuration file to be passed to goupile server.

By default the configuration file is created from `services.goupile.settings`.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

## `services.goupile.hostName`

Nginx service name for goupile service.

**Type:** `string`

**Default:**

```nix
config.networking.fqdnOrHostName
```

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

## `services.goupile.settings`

The options for `systemd.services.goupile` in ini format.

The configuration options available can be found here https://github.com/Koromix/rygel/blob/goupile/3.11.1/src/goupile/server/admin.cc#L41

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  HTTP.Port = 8888;
}
```

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

## `services.goupile.settings.Data.RootDirectory`

Goupile's data directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/goupile"
```

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

## `services.goupile.settings.HTTP.Port`

The port goupile runs on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8889
```

**Declared in:** [nixos/modules/services/web-apps/goupile.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/goupile.nix)

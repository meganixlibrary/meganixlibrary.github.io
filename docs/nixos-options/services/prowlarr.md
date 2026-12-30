---
title: "services.prowlarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.prowlarr"
license: "MIT"
options: 10
---

# services.prowlarr

## `services.prowlarr.enable`

Whether to enable Prowlarr, an indexer manager/proxy for Torrent trackers and Usenet indexers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.package`

The prowlarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.prowlarr
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.dataDir`

The directory where Prowlarr stores its data files.

Note: A bind mount will be used to mount the directory at the expected location if a different value than `/var/lib/prowlarr` is used.

**Type:** `string`

**Default:**

```nix
"/var/lib/prowlarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.environmentFiles`

Environment file to pass secret configuration values. Each line must follow the `PROWLARR__SECTION__KEY=value` pattern. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.openFirewall`

Open ports in the firewall for the Prowlarr web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.settings`

Attribute set of arbitrary config options. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

WARNING: this configuration is stored in the world-readable Nix store! For secrets use [`services.prowlarr.environmentFiles`](#servicesprowlarrenvironmentfiles).

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  update.mechanism = "internal";
  server = {
    urlbase = "localhost";
    port = 9696;
    bindaddress = "*";
  };
}
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.settings.log.analyticsEnabled`

Send Anonymous Usage Data

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.settings.server.port`

Port Number

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9696
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.settings.update.automatically`

Automatically download and install updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

## `services.prowlarr.settings.update.mechanism`

which update mechanism to use

**Type:** `null or one of "external", "builtIn", "script"`

**Default:**

```nix
"external"
```

**Declared in:** [nixos/modules/services/misc/servarr/prowlarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/prowlarr.nix)

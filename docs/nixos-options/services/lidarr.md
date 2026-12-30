---
title: "services.lidarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lidarr"
license: "MIT"
options: 12
---

# services.lidarr

## `services.lidarr.enable`

Whether to enable Lidarr, a Usenet/BitTorrent music downloader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.package`

The lidarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lidarr
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.dataDir`

The directory where Lidarr stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/lidarr/.config/Lidarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.environmentFiles`

Environment file to pass secret configuration values. Each line must follow the `LIDARR__SECTION__KEY=value` pattern. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.group`

Group under which Lidarr runs.

**Type:** `string`

**Default:**

```nix
"lidarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.openFirewall`

Open ports in the firewall for Lidarr

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.settings`

Attribute set of arbitrary config options. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

WARNING: this configuration is stored in the world-readable Nix store! For secrets use [`services.lidarr.environmentFiles`](#serviceslidarrenvironmentfiles).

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
    port = 8686;
    bindaddress = "*";
  };
}
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.settings.log.analyticsEnabled`

Send Anonymous Usage Data

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.settings.server.port`

Port Number

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8686
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.settings.update.automatically`

Automatically download and install updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.settings.update.mechanism`

which update mechanism to use

**Type:** `null or one of "external", "builtIn", "script"`

**Default:**

```nix
"external"
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

## `services.lidarr.user`

User account under which Lidarr runs.

**Type:** `string`

**Default:**

```nix
"lidarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/lidarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/lidarr.nix)

---
title: "services.radarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.radarr"
license: "MIT"
options: 12
---

# services.radarr

## `services.radarr.enable`

Whether to enable Radarr, a UsetNet/BitTorrent movie downloader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.package`

The radarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radarr
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.dataDir`

The directory where Radarr stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/radarr/.config/Radarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.environmentFiles`

Environment file to pass secret configuration values. Each line must follow the `RADARR__SECTION__KEY=value` pattern. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.group`

Group under which Radarr runs.

**Type:** `string`

**Default:**

```nix
"radarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.openFirewall`

Open ports in the firewall for the Radarr web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.settings`

Attribute set of arbitrary config options. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

WARNING: this configuration is stored in the world-readable Nix store! For secrets use [`services.radarr.environmentFiles`](#servicesradarrenvironmentfiles).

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
    port = 7878;
    bindaddress = "*";
  };
}
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.settings.log.analyticsEnabled`

Send Anonymous Usage Data

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.settings.server.port`

Port Number

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7878
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.settings.update.automatically`

Automatically download and install updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.settings.update.mechanism`

which update mechanism to use

**Type:** `null or one of "external", "builtIn", "script"`

**Default:**

```nix
"external"
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

## `services.radarr.user`

User account under which Radarr runs.

**Type:** `string`

**Default:**

```nix
"radarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/radarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/radarr.nix)

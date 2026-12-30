---
title: "services.sonarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sonarr"
license: "MIT"
options: 12
---

# services.sonarr

## `services.sonarr.enable`

Whether to enable Sonarr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.package`

The sonarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sonarr
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.dataDir`

The Sonarr home directory used to store all data. If left as the default value this directory will automatically be created before the Sonarr server starts, otherwise you are responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `string`

**Default:**

```nix
"/var/lib/sonarr/.config/NzbDrone"
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.environmentFiles`

Environment file to pass secret configuration values. Each line must follow the `SONARR__SECTION__KEY=value` pattern. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.group`

Group account under which Sonarr runs.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise you are responsible for ensuring the group exists before the Sonarr service starts.

**Type:** `string`

**Default:**

```nix
"sonarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.openFirewall`

Open ports in the firewall for the Sonarr web interface

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.settings`

Attribute set of arbitrary config options. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

WARNING: this configuration is stored in the world-readable Nix store! For secrets use [`services.sonarr.environmentFiles`](#servicessonarrenvironmentfiles).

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
    port = 8989;
    bindaddress = "*";
  };
}
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.settings.log.analyticsEnabled`

Send Anonymous Usage Data

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.settings.server.port`

Port Number

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8989
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.settings.update.automatically`

Automatically download and install updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.settings.update.mechanism`

which update mechanism to use

**Type:** `null or one of "external", "builtIn", "script"`

**Default:**

```nix
"external"
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

## `services.sonarr.user`

User account under which Sonarr runs.";

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise you are responsible for ensuring the user exists before the Sonarr service starts.

**Type:** `string`

**Default:**

```nix
"sonarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/sonarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/sonarr.nix)

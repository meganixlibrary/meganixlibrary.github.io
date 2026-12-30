---
title: "services.whisparr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.whisparr"
license: "MIT"
options: 12
---

# services.whisparr

## `services.whisparr.enable`

Whether to enable Whisparr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.package`

The whisparr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.whisparr
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.dataDir`

The directory where Whisparr stores its data files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/whisparr/.config/Whisparr"
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.environmentFiles`

Environment file to pass secret configuration values. Each line must follow the `WHISPARR__SECTION__KEY=value` pattern. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.group`

Group under which Whisparr runs.

**Type:** `string`

**Default:**

```nix
"whisparr"
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.openFirewall`

Open ports in the firewall for the Whisparr web interface.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.settings`

Attribute set of arbitrary config options. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

WARNING: this configuration is stored in the world-readable Nix store! For secrets use [`services.whisparr.environmentFiles`](#serviceswhisparrenvironmentfiles).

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
    port = 6969;
    bindaddress = "*";
  };
}
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.settings.log.analyticsEnabled`

Send Anonymous Usage Data

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.settings.server.port`

Port Number

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6969
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.settings.update.automatically`

Automatically download and install updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.settings.update.mechanism`

which update mechanism to use

**Type:** `null or one of "external", "builtIn", "script"`

**Default:**

```nix
"external"
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

## `services.whisparr.user`

User account under which Whisparr runs.

**Type:** `string`

**Default:**

```nix
"whisparr"
```

**Declared in:** [nixos/modules/services/misc/servarr/whisparr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/whisparr.nix)

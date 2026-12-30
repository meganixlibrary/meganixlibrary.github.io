---
title: "services.readarr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.readarr"
license: "MIT"
options: 12
---

# services.readarr

## `services.readarr.enable`

Whether to enable Readarr, a Usenet/BitTorrent ebook downloader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.package`

The readarr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.readarr
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.dataDir`

The directory where Readarr stores its data files.

**Type:** `string`

**Default:**

```nix
"/var/lib/readarr/"
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.environmentFiles`

Environment file to pass secret configuration values. Each line must follow the `READARR__SECTION__KEY=value` pattern. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.group`

Group under which Readarr runs.

**Type:** `string`

**Default:**

```nix
"readarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.openFirewall`

Open ports in the firewall for Readarr

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.settings`

Attribute set of arbitrary config options. Please consult the documentation at the [wiki](https://wiki.servarr.com/useful-tools#using-environment-variables-for-config).

WARNING: this configuration is stored in the world-readable Nix store! For secrets use [`services.readarr.environmentFiles`](#servicesreadarrenvironmentfiles).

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
    port = 8787;
    bindaddress = "*";
  };
}
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.settings.log.analyticsEnabled`

Send Anonymous Usage Data

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.settings.server.port`

Port Number

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8787
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.settings.update.automatically`

Automatically download and install updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.settings.update.mechanism`

which update mechanism to use

**Type:** `null or one of "external", "builtIn", "script"`

**Default:**

```nix
"external"
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

## `services.readarr.user`

User account under which Readarr runs.

**Type:** `string`

**Default:**

```nix
"readarr"
```

**Declared in:** [nixos/modules/services/misc/servarr/readarr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/servarr/readarr.nix)

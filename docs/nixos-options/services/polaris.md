---
title: "services.polaris"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.polaris"
license: "MIT"
options: 8
---

# services.polaris

## `services.polaris.enable`

Whether to enable Polaris Music Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

## `services.polaris.package`

The polaris package to use.

**Type:** `package`

**Default:**

```nix
pkgs.polaris
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

## `services.polaris.extraGroups`

Polaris' auxiliary groups.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
["media" "music"]
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

## `services.polaris.group`

Group under which Polaris is run.

**Type:** `string`

**Default:**

```nix
"polaris"
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

## `services.polaris.openFirewall`

Open the configured port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

## `services.polaris.port`

The port which the Polaris REST api and web UI should listen to. Note: polaris is hardcoded to listen to the hostname "0.0.0.0".

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5050
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

## `services.polaris.settings`

Contents for the TOML Polaris config, applied each start. Although poorly documented, an example may be found here: [test-config.toml](https://github.com/agersant/polaris/blob/374d0ca56fc0a466d797a4b252e2078607476797/test-data/config.toml)

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  settings.reindex_every_n_seconds = 7*24*60*60; # weekly, default is 1800
  settings.album_art_pattern =
    "(cover|front|folder)\.(jpeg|jpg|png|bmp|gif)";
  mount_dirs = [
    {
      name = "NAS";
      source = "/mnt/nas/music";
    }
    {
      name = "Local";
      source = "/home/my_user/Music";
    }
  ];
}
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

## `services.polaris.user`

User account under which Polaris runs.

**Type:** `string`

**Default:**

```nix
"polaris"
```

**Declared in:** [nixos/modules/services/misc/polaris.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/polaris.nix)

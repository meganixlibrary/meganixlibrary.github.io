---
title: "services.mopidy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mopidy"
license: "MIT"
options: 5
---

# services.mopidy

## `services.mopidy.enable`

Whether to enable Mopidy, a music player daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/mopidy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mopidy.nix)

## `services.mopidy.dataDir`

The directory where Mopidy stores its state.

**Type:** `string`

**Default:**

```nix
"/var/lib/mopidy"
```

**Declared in:** [nixos/modules/services/audio/mopidy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mopidy.nix)

## `services.mopidy.extensionPackages`

Mopidy extensions that should be loaded by the service.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.mopidy-spotify ]
```

**Declared in:** [nixos/modules/services/audio/mopidy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mopidy.nix)

## `services.mopidy.extraConfigFiles`

Extra config file read by Mopidy when the service starts. Later files in the list overrides earlier configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/audio/mopidy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mopidy.nix)

## `services.mopidy.settings`

The configuration that Mopidy should use. See the upstream documentation <https://docs.mopidy.com/stable/config/> for details.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mpd = {
    enabled = true;
    hostname = "::";
  };
}
```

**Declared in:** [nixos/modules/services/audio/mopidy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/mopidy.nix)

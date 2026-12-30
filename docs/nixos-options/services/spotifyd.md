---
title: "services.spotifyd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.spotifyd"
license: "MIT"
options: 4
---

# services.spotifyd

## `services.spotifyd.enable`

Whether to enable spotifyd, a Spotify playing daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/spotifyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/spotifyd.nix)

## `services.spotifyd.package`

The spotifyd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.spotifyd
```

**Declared in:** [nixos/modules/services/audio/spotifyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/spotifyd.nix)

## `services.spotifyd.config`

(Deprecated) Configuration for Spotifyd. For syntax and directives, see <https://docs.spotifyd.rs/configuration/index.html#config-file>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/audio/spotifyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/spotifyd.nix)

## `services.spotifyd.settings`

Configuration for Spotifyd. For syntax and directives, see <https://docs.spotifyd.rs/configuration/index.html#config-file>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  global = {
    bitrate = 320;
  };
}
```

**Declared in:** [nixos/modules/services/audio/spotifyd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/spotifyd.nix)

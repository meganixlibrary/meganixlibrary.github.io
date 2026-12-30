---
title: "services.gonic"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gonic"
license: "MIT"
options: 3
---

# services.gonic

## `services.gonic.enable`

Whether to enable Gonic music server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/gonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gonic.nix)

## `services.gonic.package`

The gonic package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gonic
```

**Declared in:** [nixos/modules/services/audio/gonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gonic.nix)

## `services.gonic.settings`

Configuration for Gonic, see <https://github.com/sentriz/gonic#configuration-options> for supported values.

**Type:** `attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{
  cache-path = "/var/cache/gonic";
  listen-addr = "127.0.0.1:4747";
  tls-cert = null;
  tls-key = null;
}
```

**Example:**

```nix
{
  music-path = [
    "/mnt/music"
  ];
  playlists-path = "/mnt/playlists";
  podcast-path = "/mnt/podcasts";
}
```

**Declared in:** [nixos/modules/services/audio/gonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/gonic.nix)

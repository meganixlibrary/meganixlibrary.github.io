---
title: "programs.vlc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.vlc"
license: "MIT"
options: 4
---

# programs.vlc

## `programs.vlc.enable`

Whether to enable VideoLAN's VLC media player.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/vlc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vlc.nix)

## `programs.vlc.package`

The vlc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vlc
```

**Declared in:** [nixos/modules/programs/vlc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vlc.nix)

## `programs.vlc.chromecast.openFirewall`

Open the default port (8010) in the firewall for Chromecast to work.

Make sure to use the `vlc` package with `chromecastSupport = true`, which is the default.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/vlc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vlc.nix)

## `programs.vlc.plugins`

List of VLC plugins to use.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.vlc-bittorrent ]
```

**Declared in:** [nixos/modules/programs/vlc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/vlc.nix)

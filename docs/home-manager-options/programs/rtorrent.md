---
title: "programs.rtorrent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rtorrent.html"
license: "MIT"
options: 3
---

# programs.rtorrent

## `programs.rtorrent.enable`

Whether to enable rTorrent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rtorrent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rtorrent.nix)

## `programs.rtorrent.package`

The rtorrent package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.rtorrent
```

**Declared in:** [home-manager/modules/programs/rtorrent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rtorrent.nix)

## `programs.rtorrent.extraConfig`

Configuration written to `$XDG_CONFIG_HOME/rtorrent/rtorrent.rc`. See <https://github.com/rakshasa/rtorrent/wiki/Config-Guide> for explanation about possible values.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/rtorrent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rtorrent.nix)

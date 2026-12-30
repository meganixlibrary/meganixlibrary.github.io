---
title: "services.wpaperd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wpaperd.html"
license: "MIT"
options: 3
---

# services.wpaperd

## `services.wpaperd.enable`

Whether to enable wpaperd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wpaperd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wpaperd.nix)

## `services.wpaperd.package`

The wpaperd package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wpaperd
```

**Declared in:** [home-manager/modules/services/wpaperd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wpaperd.nix)

## `services.wpaperd.settings`

Configuration written to `$XDG_CONFIG_HOME/wpaperd/wallpaper.toml`. See <https://github.com/danyspin97/wpaperd#wallpaper-configuration> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DP-2 = {
    path = "/home/foo/Pictures/Anime";
    sorting = "descending";
  };
  eDP-1 = {
    apply-shadow = true;
    path = "/home/foo/Pictures/Wallpaper";
  };
}
```

**Declared in:** [home-manager/modules/services/wpaperd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wpaperd.nix)

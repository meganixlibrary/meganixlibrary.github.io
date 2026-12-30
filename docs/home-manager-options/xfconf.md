---
title: "xfconf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/xfconf.html"
license: "MIT"
options: 1
---

# xfconf

## `xfconf.settings`

Settings to write to the Xfconf configuration system.

**Type:** `xfconf settings`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  xfce4-session = {
    "startup/ssh-agent/enabled" = false;
    "general/LockCommand" = "${pkgs.lightdm}/bin/dm-tool lock";
  };
  xfce4-desktop = {
    "backdrop/screen0/monitorLVDS-1/workspace0/last-image" =
      "${pkgs.nixos-artwork.wallpapers.stripes-logo.gnomeFilePath}";
  };
}
```

**Declared in:** [home-manager/modules/misc/xfconf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/xfconf.nix)

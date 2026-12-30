---
title: "services.network-manager-applet"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/network-manager-applet.html"
license: "MIT"
options: 2
---

# services.network-manager-applet

## `services.network-manager-applet.enable`

Whether to enable the Network Manager applet (nm-applet).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/network-manager-applet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/network-manager-applet.nix)

## `services.network-manager-applet.package`

The networkmanagerapplet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.networkmanagerapplet
```

**Declared in:** [home-manager/modules/services/network-manager-applet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/network-manager-applet.nix)

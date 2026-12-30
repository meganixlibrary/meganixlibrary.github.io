---
title: "dbus"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/dbus.html"
license: "MIT"
options: 1
---

# dbus

## `dbus.packages`

Packages whose D-Bus configuration files should be included in the configuration of the D-Bus session-wide message bus. Specifically, files in «pkg»/share/dbus-1/services will be included in the user's \$XDG_DATA_HOME/dbus-1/services directory.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/dbus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/dbus.nix)

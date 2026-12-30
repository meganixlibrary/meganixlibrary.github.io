---
title: "uninstall"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/uninstall.html"
license: "MIT"
options: 1
---

# uninstall

## `uninstall`

Whether to set up a minimal configuration that will remove all managed files and packages.

Use this with extreme care since running the generated activation script will remove all Home Manager state from your user environment. This includes removing all your historic Home Manager generations.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/misc/uninstall.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/uninstall.nix)

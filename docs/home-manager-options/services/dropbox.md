---
title: "services.dropbox"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/dropbox.html"
license: "MIT"
options: 3
---

# services.dropbox

## `services.dropbox.enable`

Whether to enable Dropbox daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/dropbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/dropbox.nix)

## `services.dropbox.package`

The dropbox-cli package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dropbox-cli
```

**Declared in:** [home-manager/modules/services/dropbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/dropbox.nix)

## `services.dropbox.path`

Where to put the Dropbox directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.home.homeDirectory}/Dropbox"
```

**Declared in:** [home-manager/modules/services/dropbox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/dropbox.nix)

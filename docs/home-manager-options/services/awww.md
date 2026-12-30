---
title: "services.awww"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/awww.html"
license: "MIT"
options: 3
---

# services.awww

## `services.awww.enable`

Whether to enable awww, An Answer to your Wayland Wallpaper Woes.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/awww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/awww.nix)

## `services.awww.package`

The awww package to use.

**Type:** `package`

**Default:**

```nix
pkgs.awww
```

**Declared in:** [home-manager/modules/services/awww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/awww.nix)

## `services.awww.extraArgs`

Options given to awww-daemon when the service is run.

See `awww-daemon --help` for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-cache"
  "--layer"
  "bottom"
]
```

**Declared in:** [home-manager/modules/services/awww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/awww.nix)

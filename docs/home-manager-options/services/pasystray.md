---
title: "services.pasystray"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pasystray.html"
license: "MIT"
options: 3
---

# services.pasystray

## `services.pasystray.enable`

Whether to enable PulseAudio system tray.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pasystray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pasystray.nix)

## `services.pasystray.package`

The pasystray package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pasystray
```

**Declared in:** [home-manager/modules/services/pasystray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pasystray.nix)

## `services.pasystray.extraOptions`

Extra command-line arguments to pass to `pasystray`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/pasystray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pasystray.nix)

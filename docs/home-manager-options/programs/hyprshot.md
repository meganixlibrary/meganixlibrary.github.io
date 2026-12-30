---
title: "programs.hyprshot"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/hyprshot.html"
license: "MIT"
options: 3
---

# programs.hyprshot

## `programs.hyprshot.enable`

Whether to enable Hyprshot the Hyprland screenshot utility.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/hyprshot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprshot.nix)

## `programs.hyprshot.package`

The hyprshot package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.hyprshot
```

**Declared in:** [home-manager/modules/programs/hyprshot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprshot.nix)

## `programs.hyprshot.saveLocation`

Set the `$HYPRSHOT_DIR` environment variable to the given location.

Hypershot will save screenshots to the first expression that resolves:

- `$HYPRSHOT_DIR`
- `$XDG_PICTURES_DIR`
- `$(xdg-user-dir PICTURES)`

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"$HOME/Pictures/Screenshots"
```

**Declared in:** [home-manager/modules/programs/hyprshot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/hyprshot.nix)

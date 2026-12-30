---
title: "programs.go-musicfox"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/go-musicfox.html"
license: "MIT"
options: 3
---

# programs.go-musicfox

## `programs.go-musicfox.enable`

Whether to enable Terminal netease cloud music client written in Go.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/go-musicfox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go-musicfox.nix)

## `programs.go-musicfox.package`

The go-musicfox package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.go-musicfox
```

**Declared in:** [home-manager/modules/programs/go-musicfox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go-musicfox.nix)

## `programs.go-musicfox.settings`

go-musicfox configuration. For available settings see <https://github.com/go-musicfox/go-musicfox/blob/master/utils/filex/embed/config.toml>.

go-musicfox rewrites this file when the theme is switched from the interface, which replaces the Home Manager link and can make the next activation fail with a file collision. Set `theme.activeTheme` here to choose a theme instead.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  startup = {
    checkUpdate = true;
    enable = true;
    loadingSeconds = 2;
    progressOutBounce = true;
    welcome = "musicfox";
  };
}
```

**Declared in:** [home-manager/modules/programs/go-musicfox.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go-musicfox.nix)

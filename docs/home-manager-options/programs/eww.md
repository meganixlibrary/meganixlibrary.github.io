---
title: "programs.eww"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/eww.html"
license: "MIT"
options: 6
---

# programs.eww

## `programs.eww.enable`

Whether to enable eww.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/eww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eww.nix)

## `programs.eww.package`

The eww package to use.

**Type:** `package`

**Default:**

```nix
pkgs.eww
```

**Declared in:** [home-manager/modules/programs/eww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eww.nix)

## `programs.eww.scssConfig`

The directory that gets symlinked to `$XDG_CONFIG_HOME/eww/eww.scss`.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  window {
    background: pink;
  }
''
```

**Declared in:** [home-manager/modules/programs/eww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eww.nix)

## `programs.eww.systemd.enable`

Whether to enable Launches Eww Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/eww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eww.nix)

## `programs.eww.systemd.target`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Declared in:** [home-manager/modules/programs/eww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eww.nix)

## `programs.eww.yuckConfig`

The content that gets symlinked to `$XDG_CONFIG_HOME/eww/eww.yuck`.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  (defwindow example
    :monitor 0
    :geometry (geometry :x "0%"
                         :y "20px"
                         :width "90%"
                         :height "30px"
                         :anchor "top center")
    :stacking "fg"
    :reserve (struts :distance "40px" :side "top")
    :windowtype "dock"
    :wm-ignore false
  "example content")
''
```

**Declared in:** [home-manager/modules/programs/eww.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eww.nix)

---
title: "programs.xmobar"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/xmobar.html"
license: "MIT"
options: 3
---

# programs.xmobar

## `programs.xmobar.enable`

Whether to enable Xmobar, a minimalistic status bar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/xmobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/xmobar.nix)

## `programs.xmobar.package`

The xmobar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.haskellPackages.xmobar
```

**Declared in:** [home-manager/modules/programs/xmobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/xmobar.nix)

## `programs.xmobar.extraConfig`

Extra configuration lines to add to `$XDG_CONFIG_HOME/xmobar/.xmobarrc`. See <https://xmobar.org/#configuration> for options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
Config
  { font        = "Fira Code"
  , borderColor = "#d0d0d0"
  , border      = FullB
  , borderWidth = 3
  , bgColor     = "#222"
  , fgColor     = "grey"
  , position    = TopSize C 99 30
  , commands    =
      [ Run Cpu ["-t", "cpu: <fc=#4eb4fa><bar> <total>%</fc>"] 10
      , Run Network "enp3s0" ["-S", "True", "-t", "eth: <fc=#4eb4fa><rx></fc>/<fc=#4eb4fa><tx></fc>"] 10
      , Run Memory ["-t","mem: <fc=#4eb4fa><usedbar> <usedratio>%</fc>"] 10
      , Run Date "date: <fc=#4eb4fa>%a %d %b %Y %H:%M:%S </fc>" "date" 10
      , Run StdinReader
      ]
  , sepChar     = "%"
  , alignSep    = "}{"
  , template    = "  %StdinReader% | %cpu% | %memory% | %enp3s0%  }{%date%  "
  }
```

**Declared in:** [home-manager/modules/programs/xmobar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/xmobar.nix)

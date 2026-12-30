---
title: "services.skhd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/skhd.html"
license: "MIT"
options: 5
---

# services.skhd

## `services.skhd.enable`

Whether to enable skhd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/skhd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/skhd.nix)

## `services.skhd.package`

The skhd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.skhd
```

**Declared in:** [home-manager/modules/services/skhd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/skhd.nix)

## `services.skhd.config`

Contents of skhd's configuration file. If empty (the default), the configuration file won't be managed.

See [documentation](https://github.com/koekeishiya/skhd) and [example](https://github.com/koekeishiya/skhd/blob/master/examples/skhdrc).

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  # open terminal, blazingly fast compared to iTerm/Hyper
  cmd - return : /Applications/kitty.app/Contents/MacOS/kitty --single-instance -d ~
  
  # open qutebrowser
  cmd + shift - return : ~/Scripts/qtb.sh
  
  # open mpv
  cmd - m : open -na /Applications/mpv.app $(pbpaste)
''
```

**Declared in:** [home-manager/modules/services/skhd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/skhd.nix)

## `services.skhd.errorLogFile`

Absolute path to log all stderr output.

**Type:** `null or absolute path or string`

**Default:**

```nix
${config.home.homeDirectory}/Library/Logs/skhd/err.log
```

**Example:**

```nix
"/Users/khaneliman/Library/Logs/skhd.log"
```

**Declared in:** [home-manager/modules/services/skhd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/skhd.nix)

## `services.skhd.outLogFile`

Absolute path to log all stdout output.

**Type:** `null or absolute path or string`

**Default:**

```nix
${config.home.homeDirectory}/Library/Logs/skhd/out.log
```

**Example:**

```nix
"/Users/khaneliman/Library/Logs/skhd.log"
```

**Declared in:** [home-manager/modules/services/skhd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/skhd.nix)

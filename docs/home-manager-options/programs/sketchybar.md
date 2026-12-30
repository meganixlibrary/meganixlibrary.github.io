---
title: "programs.sketchybar"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sketchybar.html"
license: "MIT"
options: 15
---

# programs.sketchybar

## `programs.sketchybar.enable`

Whether to enable sketchybar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.package`

The sketchybar package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sketchybar
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.config`

The sketchybar configuration. Can be specified as:

1.  A string containing the configuration content directly
2.  An attribute set with 'source' pointing to a directory containing the full configuration, and optionally 'recursive = true' to recursively copy all files
3.  An attribute set with 'text' containing inline configuration

When using a string or 'text', the appropriate shebang will be automatically added based on configType (bash or lua).

When using a directory source, it should contain a file named "sketchybarrc" which serves as the main entry point.

**Type:** `null or strings concatenated with "\n" or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
# String example - inline configuration
''
# Define colors
export COLOR_BLACK="0xff181926"
export COLOR_WHITE="0xffcad3f5"

# Configure bar
sketchybar --bar height=32 \
                position=top \
                padding_left=10 \
                padding_right=10 \
                color=$COLOR_BLACK

# Configure default values
sketchybar --default icon.font="SF Pro:Bold:14.0" \
                    icon.color=$COLOR_WHITE \
                    label.font="SF Pro:Bold:14.0" \
                    label.color=$COLOR_WHITE

# Add items to the bar
sketchybar --add item clock right \
          --set clock script="date '+%H:%M'" \
                      update_freq=10

# Update the bar
sketchybar --update
''

# Or directory example - for complex configurations
# {
#   source = ./path/to/sketchybar-config;
#   recursive = true;
# }
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.config.recursive`

Whether to enable Whether to recursively link files from `source` (if it is a directory) in `.config/sketchybar`. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

## `programs.sketchybar.config.source`

The path to be linked to `.config/sketchybar` if `source` is a directory, or to `.config/sketchybar/sketchybarrc` if it is a file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

## `programs.sketchybar.config.text`

Text to be included in `.config/sketchybar/sketchybarrc`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

## `programs.sketchybar.configType`

The type of configuration to generate.

Set to "bash" to use the standard bash configuration. Set to "lua" to use the Lua configuration via SbarLua.

**Type:** `one of "bash", "lua"`

**Default:**

```nix
"bash"
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.extraLuaPackages`

The extra Lua packages required for your plugins to work. This option accepts a function that takes a Lua package set as an argument, and selects the required Lua packages from this package set. See the example for more info.

**Type:** `function that evaluates to a(n) list of package`

**Default:**

```nix
ps: [ ]
```

**Example:**

```nix
luaPkgs: with luaPkgs; [ luautf8 ]
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.extraPackages`

Extra packages to add to PATH for the sketchybar service.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.jq ]
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.includeSystemPath`

Whether to include common system `PATH` in the wrapper. This allows sketchybar to access system binaries.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.luaPackage`

Lua interpreter to use when configType is lua.

By default this is inferred from `sbarLuaPackage.passthru.luaModule` when available.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.lua5_5
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.sbarLuaPackage`

The sbarlua package to use. Required when using a lua configuration.

**Type:** `null or package`

**Default:**

```nix
pkgs.sbarlua
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.service.enable`

Whether to enable sketchybar service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.service.errorLogFile`

Absolute path to log all stderr output.

**Type:** `null or absolute path or string`

**Default:**

```nix
${config.home.homeDirectory}/Library/Logs/sketchybar/sketchybar.err.log
```

**Example:**

```nix
"/Users/khaneliman/Library/Logs/sketchybar.log"
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

## `programs.sketchybar.service.outLogFile`

Absolute path to log all stdout output.

**Type:** `null or absolute path or string`

**Default:**

```nix
${config.home.homeDirectory}/Library/Logs/sketchybar/sketchybar.out.log
```

**Example:**

```nix
"/Users/khaneliman/Library/Logs/sketchybar.log"
```

**Declared in:** [home-manager/modules/programs/sketchybar.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sketchybar.nix)

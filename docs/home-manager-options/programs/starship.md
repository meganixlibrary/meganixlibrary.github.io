---
title: "programs.starship"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/starship.html"
license: "MIT"
options: 15
---

# programs.starship

## `programs.starship.enable`

Whether to enable starship.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.enableInteractive`

Only enable starship when the shell is interactive. This option is only valid for the Fish shell.

Some plugins require this to be set to `false` to function correctly.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.enableIonIntegration`

Whether to enable Ion integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableIonIntegration`](../home.md#homeshellenableionintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.enableTransience`

The TransientPrompt feature of Starship replaces previous prompts with a custom string. This is only a valid option for the Fish shell.

For documentation on how to change the default replacement string and for more information visit https://starship.rs/advanced-config/#transientprompt-and-transientrightprompt-in-cmd

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.package`

The starship package to use.

**Type:** `package`

**Default:**

```nix
pkgs.starship
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.configPath`

Relative path to the user's home directory where the Starship config should be stored.

**Type:** `string`

**Default:**

```nix
${config.xdg.configHome}/starship.toml
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.extraPackages`

Extra packages available to starship.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.jj-starship ]
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.presets`

Preset files to be merged with settings in order.

See <https://starship.rs/presets/> for the full list of available presets.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "nerd-font-symbols"
]
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.settings`

Configuration written to `$XDG_CONFIG_HOME/starship.toml`.

See <https://starship.rs/config/> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  add_newline = false;
  format = lib.concatStrings [
    "$line_break"
    "$package"
    "$line_break"
    "$character"
  ];
  scan_timeout = 10;
  character = {
    success_symbol = "➜";
    error_symbol = "➜";
  };
}
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.validateFiles`

Whether to validate the generated configuration files against the corresponding JSON schemas of the configured package ([`programs.starship.package`](#programsstarshippackage)) using `check-jsonschema`.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

## `programs.starship.validateFiles.config`

Whether to enable the validation of the generated configuration file (`$XDG_CONFIG_HOME/starship.toml`) against the corresponding JSON schema of the configured package using `check-jsonschema`. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/starship.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/starship.nix)

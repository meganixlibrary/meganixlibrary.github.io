---
title: "programs.nushell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nushell.html"
license: "MIT"
options: 21
---

# programs.nushell

## `programs.nushell.enable`

Whether to enable nushell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.package`

The nushell package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nushell
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.completions`

Names of completion scripts from `pkgs.nu_scripts` to load in Nushell. Each name is a directory under `custom-completions` in that package, and an unknown name fails the build. The upstream list at <https://github.com/nushell/nu_scripts/tree/main/custom-completions> can include completions newer than the packaged version.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "git"
  "gh"
]
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.configDir`

Location of the nushell config directory. This directory contains the `config.nu`, `env.nu`, and `login.nu` files, as well as history and plugin files.

**Type:** `string or absolute path`

**Default:**

```nix
if pkgs.stdenv.hostPlatform.isDarwin && !config.xdg.enable then
  "Library/Application Support/nushell"
else
  "${config.xdg.configHome}/nushell";
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.configFile`

The configuration file to be used for nushell.

See <https://www.nushell.sh/book/configuration.html#configuration> for more information.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  text = ''
    const NU_LIB_DIRS = $NU_LIB_DIRS ++ ${
      lib.hm.nushell.toNushell (lib.concatStringsSep ":" [ ./scripts ])
    }
    $env.config.filesize_metric = false
    $env.config.table_mode = 'rounded'
    $env.config.use_ls_colors = true
  '';
}
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.configFile.source`

Path of the nushell `config.nu` file to use. If the text option is set, it will be preferred.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.configFile.text`

Text of the nushell `config.nu` file. If unset then the source option will be preferred.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
if source is defined, the content of source, otherwise empty
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.envFile`

The environment variables file to be used for nushell.

See <https://www.nushell.sh/book/configuration.html#configuration> for more information.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
''
  $env.FOO = 'BAR'
''
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.envFile.source`

Path of the nushell `env.nu` file to use. If the text option is set, it will be preferred.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.envFile.text`

Text of the nushell `env.nu` file. If unset then the source option will be preferred.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
if source is defined, the content of source, otherwise empty
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.environmentVariables`

Environment variables to be set.

Inline values can be set with `lib.hm.nushell.mkNushellInline`.

**Type:** `attribute set of (null or (Nushell inline value) or boolean or signed integer or floating point number or string or absolute path or (attribute set of Nushell values) or (list of Nushell values))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  FOO = "BAR";
  LIST_VALUE = [ "foo" "bar" ];
  PROMPT_COMMAND = lib.hm.nushell.mkNushellInline ''{|| "> "}'';
  ENV_CONVERSIONS.PATH = {
    from_string = lib.hm.nushell.mkNushellInline "{|s| $s | split row (char esep) }";
    to_string = lib.hm.nushell.mkNushellInline "{|v| $v | str join (char esep) }";
  };
}
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.extraConfig`

Additional configuration to add to the nushell configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.extraEnv`

Additional configuration to add to the nushell environment variables file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.extraLogin`

Additional configuration to add to the nushell login file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.loadSessionVariables`

Whether to load the Home Manager session environment, such as [`home.sessionVariables`](../home.md#homesessionvariables) and [`home.sessionPath`](../home.md#homesessionpath), in `env.nu` when Nushell starts without it, for example as a login shell. When Home Manager is used as a NixOS or nix-darwin module, the system environment is loaded too.

Enabling this makes Home Manager manage `env.nu`. Put other environment configuration in [`programs.nushell.envFile`](#programsnushellenvfile) or [`programs.nushell.extraEnv`](#programsnushellextraenv).

**Type:** `boolean`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "26.11" then true else false
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.loginFile`

The login file to be used for nushell upon logging in.

See <https://www.nushell.sh/book/configuration.html#configuring-nu-as-a-login-shell> for more information.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
''
  # Prints "Hello, World" upon logging into tty1
  if (tty) == "/dev/tty1" {
    echo "Hello, World"
  }
''
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.loginFile.source`

Path of the nushell `login.nu` file to use. If the text option is set, it will be preferred.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.loginFile.text`

Text of the nushell `login.nu` file. If unset then the source option will be preferred.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
if source is defined, the content of source, otherwise empty
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.plugins`

A list of nushell plugins to write to the plugin registry file.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.nushellPlugins.formats ]
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.settings`

Nushell settings. These will be flattened and assigned one by one to `$env.config` to avoid overwriting the default or existing options.

For example:

```nix
{
  show_banner = false;
  completions.external = {
    enable = true;
    max_results = 200;
  };
}
```

becomes:

```nushell
$env.config.completions.external.enable = true
$env.config.completions.external.max_results = 200
$env.config.show_banner = false
```

**Type:** `attribute set of (null or (Nushell inline value) or boolean or signed integer or floating point number or string or absolute path or (attribute set of Nushell values) or (list of Nushell values))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  history = {
    format = "sqlite";
  };
  show_banner = false;
}
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

## `programs.nushell.shellAliases`

An attribute set that maps aliases (the top level attribute names in this option) to command strings or directly to build outputs.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  g = "git";
  ll = "ls -l";
}
```

**Declared in:** [home-manager/modules/programs/nushell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nushell.nix)

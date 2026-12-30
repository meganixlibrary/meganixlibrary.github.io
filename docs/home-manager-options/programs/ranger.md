---
title: "programs.ranger"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ranger.html"
license: "MIT"
options: 13
---

# programs.ranger

## `programs.ranger.enable`

Whether to enable ranger file manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.package`

The ranger package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ranger
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.aliases`

Aliases written to `$XDG_CONFIG_HOME/ranger/rc.conf`.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  e = "edit";
  filter = "scout -prts";
  setl = "setlocal";
}
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.extraConfig`

Extra configuration lines to add to `$XDG_CONFIG_HOME/ranger/rc.conf`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.extraPackages`

Extra packages added to ranger.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.mappings`

Mappings written to `$XDG_CONFIG_HOME/ranger/rc.conf`.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Q = "quitall";
  q = "quit";
}
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.plugins`

List of files to be added to `$XDG_CONFIG_HOME/ranger/plugins/`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "zoxide";
    src = builtins.fetchGit {
      url = "https://github.com/jchook/ranger-zoxide.git";
      rev = "363df97af34c96ea873c5b13b035413f56b12ead";
    };
  }
]
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.plugins.*.name`

Name of the plugin linked to `$XDG_CONFIG_HOME/ranger/plugins/`. In the case of a single-file plugin, it must also have `.py` suffix.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.plugins.*.src`

The plugin file or directory.

**Type:** `absolute path`

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.rifle`

Settings written to `$XDG_CONFIG_HOME/ranger/rifle.conf`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.rifle.*.command`

A command to run for the matching file.

**Type:** `string`

**Example:**

```nix
"${pkgs.vim}/bin/vim -- \"$@\""
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.rifle.*.condition`

A condition to match a file.

**Type:** `string`

**Example:**

```nix
"mime ^text, label editor"
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

## `programs.ranger.settings`

Settings written to `$XDG_CONFIG_HOME/ranger/rc.conf`.

**Type:** `attribute set of (boolean or floating point number or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  column_ratios = "1,3,3";
  confirm_on_delete = "never";
  scroll_offset = 8;
  unicode_ellipsis = true;
}
```

**Declared in:** [home-manager/modules/programs/ranger.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ranger.nix)

---
title: "programs.lf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/lf.html"
license: "MIT"
options: 9
---

# programs.lf

## `programs.lf.enable`

Whether to enable lf.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.package`

The lf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lf
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.cmdKeybindings`

Keys to bind to command line commands which can only be one of the builtin commands. Keys set to null or an empty string are deleted.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "<c-g>" = "cmd-escape";
}
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.commands`

Commands to declare. Commands set to null or an empty string are deleted.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  get-mime-type = "%xdg-mime query filetype \"$f\"";
  open = "$$OPENER $f";
}
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.extraConfig`

Custom lfrc lines.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  $mkdir -p ~/.trash
''
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.keybindings`

Keys to bind. Keys set to null or an empty string are deleted.

**Type:** `attribute set of (null or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  D = "trash";
  U = "!du -sh";
  gg = null;
  gh = "cd ~";
  i = "$less $f";
}
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.previewer.keybinding`

Key to bind to the script at `previewer.source` and pipe through less. Setting to null will not bind any key.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"i"
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.previewer.source`

Script or executable to use to preview files. Sets lf's `previewer` option.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.writeShellScript "pv.sh" ''
  #!/bin/sh

  case "$1" in
      *.tar*) tar tf "$1";;
      *.zip) unzip -l "$1";;
      *.rar) unrar l "$1";;
      *.7z) 7z l "$1";;
      *.pdf) pdftotext "$1" -;;
      *) highlight -O ansi "$1" || cat "$1";;
  esac
''
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

## `programs.lf.settings`

An attribute set of lf settings. See the lf documentation for detailed descriptions of these options. Prefer `programs.lf.previewer.*` for setting lf's `previewer` option. All string options are quoted with double quotes.

**Type:** `attribute set of (string or signed integer or list of (string or signed integer) or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  number = true;
  ratios = [
    1
    1
    2
  ];
  tabstop = 4;
}
```

**Declared in:** [home-manager/modules/programs/lf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lf.nix)

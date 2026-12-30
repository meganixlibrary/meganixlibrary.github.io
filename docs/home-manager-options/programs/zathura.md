---
title: "programs.zathura"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/zathura.html"
license: "MIT"
options: 5
---

# programs.zathura

## `programs.zathura.enable`

Whether to enable Zathura, a highly customizable and functional document viewer focused on keyboard interaction.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/zathura.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zathura.nix)

## `programs.zathura.package`

The zathura package to use. Set programs.zathura.package to null if package is already provided

**Type:** `null or package`

**Default:**

```nix
pkgs.zathura
```

**Declared in:** [home-manager/modules/programs/zathura.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zathura.nix)

## `programs.zathura.extraConfig`

Additional commands for zathura that will be added to the `zathurarc` file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/zathura.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zathura.nix)

## `programs.zathura.mappings`

Add `:map` mappings to zathura and make them permanent. See `zathurarc(5)` for the full list of possible mappings.

You can create a mode-specific mapping by specifying the mode before the key: `"[normal] <C-b>" = "scroll left";`

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "<Right>" = "navigate next";
  D = "toggle_page_mode";
  "[fullscreen] <C-i>" = "zoom in";
}
```

**Declared in:** [home-manager/modules/programs/zathura.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zathura.nix)

## `programs.zathura.options`

Add `:set` command options to zathura and make them permanent. See `zathurarc(5)` for the full list of options.

**Type:** `attribute set of (string or boolean or signed integer or floating point number)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  default-bg = "#000000";
  default-fg = "#FFFFFF";
}
```

**Declared in:** [home-manager/modules/programs/zathura.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/zathura.nix)

---
title: "programs.superfile"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/superfile.html"
license: "MIT"
options: 11
---

# programs.superfile

## `programs.superfile.enable`

Whether to enable superfile - Pretty fancy and modern terminal file manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.package`

The superfile package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.superfile
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.firstUseCheck`

Enables the first time use popup.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.hotkeys`

Hotkey configuration written to `$XDG_CONFIG_HOME/superfile/hotkeys.toml` (linux) or `Library/Application Support/superfile/hotkeys.toml` (darwin), See <https://superfile.netlify.app/configure/custom-hotkeys/> for supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
confirm = [
  "enter"
  "right"
  "l"
];
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.metadataPackage`

The exiftool package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.exiftool
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.pinnedFolders`

Entries that get added to the pinned panel.

**Type:** `list of (open submodule of (JSON value))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "Nix Store";
    location = "/nix/store";
  }
];
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.pinnedFolders.*.location`

Location of the pinned entry.

**Type:** `absolute path`

**Example:**

```nix
"/nix/store"
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.pinnedFolders.*.name`

Name that will be shown.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Nix Store"
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.settings`

Configuration written to `$XDG_CONFIG_HOME/superfile/config.toml` (linux) or `Library/Application Support/superfile/config.toml` (darwin), See <https://superfile.netlify.app/configure/superfile-config/> for supported values.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
theme = "catppuccin-frappe";
default_sort_type = 0;
transparent_background = false;
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.themes`

Theme files written to `$XDG_CONFIG_HOME/superfile/theme/` (linux) or `Library/Application Support/superfile/theme/` (darwin), See <https://superfile.netlify.app/configure/custom-theme/> for supported values.

**Type:** `attribute set of (TOML value or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
myTheme = {
  code_syntax_highlight = "catppuccin-latte";

  file_panel_border = "#101010";
  sidebar_border = "#101011";
  footer_border = "#101012";

  gradient_color = [
    "#101013"
    "#101014"
  ];

  # ...
};
myOtherFavoriteTheme = {
  code_syntax_highlight = "catppuccin-mocha";

  file_panel_border = "#505050";
  sidebar_border = "#505051";
  footer_border = "#505052";

  gradient_color = [
    "#505053"
    "#505054"
  ];

  # ...
};
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

## `programs.superfile.zoxidePackage`

The zoxide package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.zoxide
```

**Declared in:** [home-manager/modules/programs/superfile.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/superfile.nix)

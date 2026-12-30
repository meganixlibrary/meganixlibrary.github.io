---
title: "programs.gitui"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gitui.html"
license: "MIT"
options: 4
---

# programs.gitui

## `programs.gitui.enable`

Whether to enable gitui, blazing fast terminal-ui for git written in rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gitui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gitui.nix)

## `programs.gitui.package`

The gitui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gitui
```

**Declared in:** [home-manager/modules/programs/gitui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gitui.nix)

## `programs.gitui.keyConfig`

Key config in Ron file format. This is written to `$XDG_CONFIG_HOME/gitui/key_config.ron`.

**Type:** `absolute path or strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  exit: Some(( code: Char('c'), modifiers: ( bits: 2,),)),
  quit: Some(( code: Char('q'), modifiers: ( bits: 0,),)),
  exit_popup: Some(( code: Esc, modifiers: ( bits: 0,),)),
''
```

**Declared in:** [home-manager/modules/programs/gitui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gitui.nix)

## `programs.gitui.theme`

Theme in Ron file format. This is written to `$XDG_CONFIG_HOME/gitui/theme.ron`.

**Type:** `absolute path or strings concatenated with "\n"`

**Default:**

```nix
''
  (
    selected_tab: Reset,
    command_fg: White,
    selection_bg: Blue,
    selection_fg: White,
    cmdbar_bg: Blue,
    cmdbar_extra_lines_bg: Blue,
    disabled_fg: DarkGray,
    diff_line_add: Green,
    diff_line_delete: Red,
    diff_file_added: LightGreen,
    diff_file_removed: LightRed,
    diff_file_moved: LightMagenta,
    diff_file_modified: Yellow,
    commit_hash: Magenta,
    commit_time: LightCyan,
    commit_author: Green,
    danger_fg: Red,
    push_gauge_bg: Blue,
    push_gauge_fg: Reset,
    tag_fg: LightMagenta,
    branch_fg: LightYellow,
  )
''
```

**Declared in:** [home-manager/modules/programs/gitui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gitui.nix)

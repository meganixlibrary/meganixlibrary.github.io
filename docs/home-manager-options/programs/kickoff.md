---
title: "programs.kickoff"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kickoff.html"
license: "MIT"
options: 3
---

# programs.kickoff

## `programs.kickoff.enable`

Whether to enable kickoff.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kickoff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kickoff.nix)

## `programs.kickoff.package`

The kickoff package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.kickoff
```

**Declared in:** [home-manager/modules/programs/kickoff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kickoff.nix)

## `programs.kickoff.settings`

Configuration settings for kickoff. All the available options can be found here: <https://github.com/j0ru/kickoff/blob/main/assets/default_config.toml>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  padding = 100;
  font_size = 32;
  search.show_hidden_files = false;
  history.decrease_interval = 48;
  
  keybinding = {
    paste = [ "ctrl+v" ];
    execute = [ "KP_Enter" "Return" ];
    complete = [ "Tab" ];
  };
''
```

**Declared in:** [home-manager/modules/programs/kickoff.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kickoff.nix)

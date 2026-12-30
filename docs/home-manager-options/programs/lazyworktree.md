---
title: "programs.lazyworktree"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/lazyworktree.html"
license: "MIT"
options: 7
---

# programs.lazyworktree

## `programs.lazyworktree.enable`

Whether to enable lazyworktree.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/lazyworktree.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazyworktree.nix)

## `programs.lazyworktree.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lazyworktree.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazyworktree.nix)

## `programs.lazyworktree.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lazyworktree.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazyworktree.nix)

## `programs.lazyworktree.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/lazyworktree.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazyworktree.nix)

## `programs.lazyworktree.package`

The lazyworktree package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.lazyworktree
```

**Declared in:** [home-manager/modules/programs/lazyworktree.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazyworktree.nix)

## `programs.lazyworktree.settings`

Configuration written to `$XDG_CONFIG_HOME/lazyworktree/config.yaml`. See <https://github.com/chmouel/lazyworktree?tab=readme-ov-file#global-configuration-yaml> for supported values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  auto_refresh = true;
  ci_auto_refresh = false;
  disable_pr = false;
  fuzzy_finder_input = false;
  icon_set = "nerd-font-v3";
  layout = "default";
  palette_mru = true;
  palette_mru_limit = 5;
  refresh_interval = 10;
  search_auto_select = false;
  sort_mode = "switched";
  worktree_dir = "~/.local/share/worktrees";
}
```

**Declared in:** [home-manager/modules/programs/lazyworktree.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazyworktree.nix)

## `programs.lazyworktree.shellWrapperName`

Name of the shell wrapper that launches lazyworktree and changes to the selected worktree directory on exit. This option only has an effect when at least one shell integration option is enabled.

**Type:** `string`

**Default:**

```nix
"lwt"
```

**Example:**

```nix
"wt"
```

**Declared in:** [home-manager/modules/programs/lazyworktree.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/lazyworktree.nix)

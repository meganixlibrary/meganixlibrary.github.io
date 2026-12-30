---
title: "programs.worktrunk"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/worktrunk.html"
license: "MIT"
options: 13
---

# programs.worktrunk

## `programs.worktrunk.enable`

Whether to enable worktrunk.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.enableBashIntegration`

Whether to enable Bash integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableBashIntegration`](../home.md#homeshellenablebashintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.enableFishIntegration`

Whether to enable Fish integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableFishIntegration`](../home.md#homeshellenablefishintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.enableNushellIntegration`

Whether to enable Nushell integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableNushellIntegration`](../home.md#homeshellenablenushellintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.package`

The worktrunk package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.worktrunk
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.claudeCodeIntegration.enable`

Whether to enable Integrate worktrunk with Claude Code's statusLine, worktree isolation, and skills.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.claudeCodeIntegration.activityTrackingHooks`

Whether to enable Claude Code activity-tracking state markers (🤖/💬 in wt list).

**Type:** `boolean`

**Default:**

```nix
config.programs.worktrunk.claudeCodeIntegration.enable
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.claudeCodeIntegration.configurationSkill`

Whether to enable Worktrunk's /worktrunk configuration skill.

Warning: this should not be enabled together with `settings`, as the skill may attempt to modify the Home Manager-managed Worktrunk configuration file. Such edits will fail due to insufficient permissions and may cause the agent to attempt unsafe workarounds such as using elevated privileges .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.claudeCodeIntegration.statusLine`

Whether to enable Claude Code statusLine powered by worktrunk.

**Type:** `boolean`

**Default:**

```nix
config.programs.worktrunk.claudeCodeIntegration.enable
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.claudeCodeIntegration.switchCreateSkill`

Whether to enable worktrunk's /wt-switch-create skill.

**Type:** `boolean`

**Default:**

```nix
config.programs.worktrunk.claudeCodeIntegration.enable
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.claudeCodeIntegration.worktreeHooks`

Whether to enable Claude Code WorktreeCreate/WorktreeRemove hooks.

**Type:** `boolean`

**Default:**

```nix
config.programs.worktrunk.claudeCodeIntegration.enable
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

## `programs.worktrunk.settings`

Configuration written to `$XDG_CONFIG_HOME/worktrunk/config.toml`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  post-start = {
    copy = "wt step copy-ignored";
  };
  skip-shell-integration-prompt = true;
}
```

**Declared in:** [home-manager/modules/programs/worktrunk.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/worktrunk.nix)

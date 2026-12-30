---
title: "programs.aider-chat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/aider-chat.html"
license: "MIT"
options: 3
---

# programs.aider-chat

## `programs.aider-chat.enable`

Whether to enable aider-chat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/aider-chat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aider-chat.nix)

## `programs.aider-chat.package`

The aider-chat package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.aider-chat
```

**Declared in:** [home-manager/modules/programs/aider-chat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aider-chat.nix)

## `programs.aider-chat.settings`

Configuration settings for aider-chat. All the available options can be found here: <https://aider.chat/docs/config/aider_conf.html#sample-yaml-config-file>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  architect = true;
  auto-accept-architect = false;
  cache-prompts = true;
  check-model-accepts-settings = false;
  dark-mode = true;
  dirty-commits = false;
  lint = true;
  show-model-warnings = false;
  verify-ssl = false;
}
```

**Declared in:** [home-manager/modules/programs/aider-chat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/aider-chat.nix)

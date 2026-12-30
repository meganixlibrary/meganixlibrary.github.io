---
title: "programs.discord"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/discord.html"
license: "MIT"
options: 6
---

# programs.discord

## `programs.discord.enable`

Whether to enable Discord, the chat platform.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/discord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discord.nix)

## `programs.discord.package`

The discord package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.discord
```

**Declared in:** [home-manager/modules/programs/discord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discord.nix)

## `programs.discord.configName`

Name of the subdirectory where `settings.json` is linked under. For example discord-canary uses `discordcanary`.

**Type:** `string`

**Default:**

```nix
"discord"
```

**Example:**

```nix
"discordptb"
```

**Declared in:** [home-manager/modules/programs/discord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discord.nix)

## `programs.discord.settings`

Configuration for Discord. The schema does not seem to be documented anywhere

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DANGEROUS_ENABLE_DEVTOOLS_ONLY_ENABLE_IF_YOU_KNOW_WHAT_YOURE_DOING = true;
}
```

**Declared in:** [home-manager/modules/programs/discord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discord.nix)

## `programs.discord.settings.DANGEROUS_ENABLE_DEVTOOLS_ONLY_ENABLE_IF_YOU_KNOW_WHAT_YOURE_DOING`

Whether to enable Chrome's devtools inside Discord

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/discord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discord.nix)

## `programs.discord.settings.SKIP_HOST_UPDATE`

Whether to skip Discord's automatic update checks at startup

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/discord.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/discord.nix)

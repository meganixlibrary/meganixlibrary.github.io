---
title: "programs.ninjabrain-bot"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ninjabrain-bot.html"
license: "MIT"
options: 3
---

# programs.ninjabrain-bot

## `programs.ninjabrain-bot.enable`

Whether to enable Ninjabrain Bot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ninjabrain-bot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ninjabrain-bot.nix)

## `programs.ninjabrain-bot.package`

The ninjabrain-bot package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ninjabrain-bot
```

**Declared in:** [home-manager/modules/programs/ninjabrain-bot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ninjabrain-bot.nix)

## `programs.ninjabrain-bot.settings`

Ninjabrain Bot preferences written to `$HOME/.java/.userPrefs/ninjabrainbot/prefs.xml`.

Attribute names must use the preference keys understood by Ninjabrain Bot. Boolean, integer, floating-point, and string values are supported.

**Type:** `attribute set of (boolean or floating point number or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  always_on_top = true;
  language_v2 = "en-US";
  sigma = 0.05;
  theme = 1;
}
```

**Declared in:** [home-manager/modules/programs/ninjabrain-bot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ninjabrain-bot.nix)

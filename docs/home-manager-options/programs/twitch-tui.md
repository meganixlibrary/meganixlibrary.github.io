---
title: "programs.twitch-tui"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/twitch-tui.html"
license: "MIT"
options: 3
---

# programs.twitch-tui

## `programs.twitch-tui.enable`

Whether to enable twitch-tui.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/twitch-tui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/twitch-tui.nix)

## `programs.twitch-tui.package`

The twitch-tui package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.twitch-tui
```

**Declared in:** [home-manager/modules/programs/twitch-tui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/twitch-tui.nix)

## `programs.twitch-tui.settings`

Configuration settings for twitch-tui. All the available options can be found here: <https://github.com/Xithrius/twitch-tui/blob/main/default-config.toml>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  terminal = {
    delay = 30;
    first_state = "dashboard";
    log_file = "";
    log_level = "info";
    maximum_messages = 500;
  };
  twitch = {
    channel = "";
    server = "wss://eventsub.wss.twitch.tv/ws";
    token = "";
    username = "";
  };
}
```

**Declared in:** [home-manager/modules/programs/twitch-tui.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/twitch-tui.nix)

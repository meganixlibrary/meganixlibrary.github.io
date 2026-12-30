---
title: "programs.halloy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/halloy.html"
license: "MIT"
options: 4
---

# programs.halloy

## `programs.halloy.enable`

Whether to enable halloy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/halloy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/halloy.nix)

## `programs.halloy.package`

The halloy package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.halloy
```

**Declared in:** [home-manager/modules/programs/halloy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/halloy.nix)

## `programs.halloy.settings`

Configuration settings for halloy. All available options can be found here: <https://halloy.chat/configuration.html>. Note that halloy requires at least one `server` to be configured, see example.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "buffer.channel.topic" = {
    enabled = true;
  };
  "servers.liberachat" = {
    channels = [
      "#halloy"
    ];
    nickname = "halloy-user";
    server = "irc.libera.chat";
  };
}
```

**Declared in:** [home-manager/modules/programs/halloy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/halloy.nix)

## `programs.halloy.themes`

Each theme is written to `$XDG_CONFIG_HOME/halloy/themes/NAME.toml`. See <https://halloy.chat/configuration/themes> for more information.

**Type:** `attribute set of (TOML value or strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  my-theme = {
    general = {
      background = "<string>";
      border = "<string>";
      horizontal_rule = "<string>";
      unread_indicator = "<string>";
    };
    text = {
      primary = "<string>";
      secondary = "<string>";
      tertiary = "<string>";
      success = "<string>";
      error = "<string>";
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/halloy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/halloy.nix)

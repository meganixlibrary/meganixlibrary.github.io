---
title: "programs.feedr"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/feedr.html"
license: "MIT"
options: 3
---

# programs.feedr

## `programs.feedr.enable`

Whether to enable Feedr, a feature-rich terminal-based RSS/Atom feed reader written in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/feedr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feedr.nix)

## `programs.feedr.package`

The feedr package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.feedr
```

**Declared in:** [home-manager/modules/programs/feedr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feedr.nix)

## `programs.feedr.settings`

Settings for feedr.

Configuration written to `$XDG_CONFIG_HOME/feedr/config.toml`.

Options are listed on the github: <https://github.com/bahdotsh/feedr>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  general = {
    max_dashboard_items = 100;
    auto_refresh_interval = 0;
    refresh_enabled = false;
    refresh_rate_limit_delay = 2000;
  };

  network = {
    http_timeout = 15;
    user_agent = "Mozilla/5.0 (compatible; Feedr/1.0; +https://github.com/bahdotsh/feedr)";
  };

  ui = {
    tick_rate = 100;
    error_display_timeout = 3000;
    theme = "dark";
    compact_mode = "auto";
  };

  default_feeds = [
    {
      url = "https://nixos.org/blog/stories-rss.xml";
      category = "NixOS";
    }
  ];
};
```

**Declared in:** [home-manager/modules/programs/feedr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/feedr.nix)

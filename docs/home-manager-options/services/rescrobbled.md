---
title: "services.rescrobbled"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/rescrobbled.html"
license: "MIT"
options: 3
---

# services.rescrobbled

## `services.rescrobbled.enable`

Whether to enable rescrobbled, a MPRIS music scrobbler daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/rescrobbled.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/rescrobbled.nix)

## `services.rescrobbled.package`

The rescrobbled package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rescrobbled
```

**Declared in:** [home-manager/modules/services/rescrobbled.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/rescrobbled.nix)

## `services.rescrobbled.settings`

Configuration written to `$XDG_CONFIG_HOME/rescrobbled/config.toml` See <https://github.com/InputUsername/rescrobbled#configuration> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  filter-script = "path/to/script";
  lastfm-key = "Last.fm API key";
  lastfm-secret = "Last.fm API secret";
  listenbrainz = [
    {
      token = "User token";
      url = "Custom API URL";
    }
  ];
  min-play-time = 0;
  player-whitelist = [
    "Player MPRIS identity or bus name"
  ];
  use-track-start-timestamp = false;
}
```

**Declared in:** [home-manager/modules/services/rescrobbled.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/rescrobbled.nix)

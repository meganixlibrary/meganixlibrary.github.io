---
title: "services.listenbrainz-mpd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/listenbrainz-mpd.html"
license: "MIT"
options: 3
---

# services.listenbrainz-mpd

## `services.listenbrainz-mpd.enable`

Whether to enable listenbrainz-mpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/listenbrainz-mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/listenbrainz-mpd.nix)

## `services.listenbrainz-mpd.package`

The listenbrainz-mpd package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.listenbrainz-mpd
```

**Declared in:** [home-manager/modules/services/listenbrainz-mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/listenbrainz-mpd.nix)

## `services.listenbrainz-mpd.settings`

Configuration for listenbrainz-mpd written to `$XDG_CONFIG_HOME/listenbrainz-mpd/config.toml`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  submission = {
    token_file = "/run/secrets/listenbrainz-mpd";
  };
}
```

**Declared in:** [home-manager/modules/services/listenbrainz-mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/listenbrainz-mpd.nix)

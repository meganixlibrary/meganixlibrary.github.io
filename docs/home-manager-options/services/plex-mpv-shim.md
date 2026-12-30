---
title: "services.plex-mpv-shim"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/plex-mpv-shim.html"
license: "MIT"
options: 4
---

# services.plex-mpv-shim

## `services.plex-mpv-shim.enable`

Whether to enable Plex mpv shim.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/plex-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/plex-mpv-shim.nix)

## `services.plex-mpv-shim.package`

The plex-mpv-shim package to use.

**Type:** `package`

**Default:**

```nix
pkgs.plex-mpv-shim
```

**Declared in:** [home-manager/modules/services/plex-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/plex-mpv-shim.nix)

## `services.plex-mpv-shim.mutableSettings`

Whether to merge [`services.plex-mpv-shim.settings`](#servicesplex-mpv-shimsettings) into a writable `conf.json` at activation instead of linking it from the Nix store.

Plex mpv shim writes this file when it loads settings and whenever a setting is changed from its menu or a Plex remote. With a linked file those writes fail, and the generated player identity (`client_uuid`) is not kept across restarts.

When enabled, declared settings override existing values and other keys are preserved, including settings later removed from [`services.plex-mpv-shim.settings`](#servicesplex-mpv-shimsettings). Changed settings trigger a restart when automatic systemd service switching is enabled. If [`systemd.user.startServices`](../systemd.md#systemduserstartservices) is `false` or `"suggest"`, restart the shim manually to load changed settings. A running shim can still write its old values back between the merge and restart; stop it before switching and start it afterward to avoid this window.

Disabling this option later leaves the writable `conf.json` in place. If settings are nonempty, move or remove it before switching, or Home Manager reports a file collision.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/plex-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/plex-mpv-shim.nix)

## `services.plex-mpv-shim.settings`

Configuration written to `$XDG_CONFIG_HOME/plex-mpv-shim/conf.json`. See [`services.plex-mpv-shim.mutableSettings`](#servicesplex-mpv-shimmutablesettings) for how the file is managed, and <https://github.com/iwalton3/plex-mpv-shim/blob/master/README.md> for the configuration documentation.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  adaptive_transcode = false;
  allow_http = false;
  always_transcode = false;
  audio_ac3passthrough = false;
  audio_dtspassthrough = false;
  auto_play = true;
  auto_transcode = true;
}
```

**Declared in:** [home-manager/modules/services/plex-mpv-shim.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/plex-mpv-shim.nix)

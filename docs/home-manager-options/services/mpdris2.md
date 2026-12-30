---
title: "services.mpdris2"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mpdris2.html"
license: "MIT"
options: 3
---

# services.mpdris2

## `services.mpdris2.enable`

Whether to enable mpDris2 the MPD to MPRIS2 bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpdris2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2.nix)

## `services.mpdris2.package`

The mpdris2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mpdris2
```

**Declared in:** [home-manager/modules/services/mpdris2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2.nix)

## `services.mpdris2.settings`

Configuration settings for mpDris2. The settings are written to `$XDG_CONFIG_HOME/mpDris2/mpDris2.conf`.

These settings are written to the world-readable Nix store, so avoid putting a private `Connection.password` here. To keep it out of the store, you can set `MPD_HOST=password@host` in a file referenced by `systemd.user.services.mpdris2.Service.EnvironmentFile`; mpDris2 then uses the host and password from `MPD_HOST` instead of the ones in this file.

See <https://github.com/eonpatapon/mpDris2/blob/master/src/mpDris2.conf> for available settings.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Library = {
    cover_regex = "^(album|cover).*$";
  };
  Notify = {
    summary = "%artist% - %title%";
    timeout = 5000;
    urgency = 1;
  };
}
```

**Declared in:** [home-manager/modules/services/mpdris2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpdris2.nix)

---
title: "services.psd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/psd.html"
license: "MIT"
options: 6
---

# services.psd

## `services.psd.enable`

Whether to enable Profile-sync-daemon service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/psd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/psd.nix)

## `services.psd.package`

The profile-sync-daemon package to use.

**Type:** `package`

**Default:**

```nix
pkgs.profile-sync-daemon
```

**Declared in:** [home-manager/modules/services/psd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/psd.nix)

## `services.psd.backupLimit`

Maximum number of crash recovery snapshots to keep (the oldest ones are deleted first).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5
```

**Declared in:** [home-manager/modules/services/psd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/psd.nix)

## `services.psd.browsers`

A list of browsers to sync. An empty list will enable all browsers to be managed by profile-sync-daemon.

Available choices are: chromium chromium-dev conkeror.mozdev.org epiphany falkon firefox firefox-trunk google-chrome google-chrome-beta google-chrome-unstable heftig-aurora icecat inox luakit midori opera opera-beta opera-developer opera-legacy otter-browser qupzilla qutebrowser palemoon rekonq seamonkey surf vivaldi vivaldi-snapshot

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "chromium"
  "google-chrome"
  "firefox"
]
```

**Declared in:** [home-manager/modules/services/psd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/psd.nix)

## `services.psd.resyncTimer`

The amount of time to wait before syncing browser profiles back to the disk.

Takes a systemd time span, see [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html). The time unit defaults to seconds if omitted.

**Type:** `string`

**Default:**

```nix
"1h"
```

**Example:**

```nix
"1h 30min"
```

**Declared in:** [home-manager/modules/services/psd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/psd.nix)

## `services.psd.useBackup`

Whether to completely enable or disable the crash recovery feature.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/psd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/psd.nix)

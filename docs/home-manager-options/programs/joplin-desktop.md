---
title: "programs.joplin-desktop"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/joplin-desktop.html"
license: "MIT"
options: 3
---

# programs.joplin-desktop

## `programs.joplin-desktop.enable`

Whether to enable joplin-desktop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/joplin-desktop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joplin-desktop.nix)

## `programs.joplin-desktop.package`

The joplin-desktop package to use.

**Type:** `package`

**Default:**

```nix
pkgs.joplin-desktop
```

**Declared in:** [home-manager/modules/programs/joplin-desktop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joplin-desktop.nix)

## `programs.joplin-desktop.settings`

Settings merged into the writable `$XDG_CONFIG_HOME/joplin-desktop/settings.json` during activation. Settings not configured here are preserved. If no settings remain after omitting top-level null values and empty strings, activation leaves the file untouched and does not create it.

Dotted names such as `"sync.interval"` are literal JSON keys. Sync targets and intervals use Joplin's numeric values. For example, target `7` selects Dropbox and interval `600` selects ten minutes. Target `0` disables sync and interval `0` disables automatic sync.

Top-level null values and empty strings are omitted, leaving existing application settings unchanged. False, zero, empty lists, and empty objects are written. Deprecated editor and sync options supply compatibility defaults that explicit settings can override.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "markdown.plugin.mark" = true;
  newNoteFocus = "title";
  "sync.interval" = 600;
  "sync.target" = 7;
}
```

**Declared in:** [home-manager/modules/programs/joplin-desktop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/joplin-desktop.nix)

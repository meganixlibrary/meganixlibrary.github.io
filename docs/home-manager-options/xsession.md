---
title: "xsession"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/xsession.html#opt-xsession.enable"
license: "MIT"
options: 6
---

# xsession

More options under `xsession` are on their own pages: see [the list](index/_module-xsession.md#options-under-xsession).

## `xsession.enable`

Whether to enable X Session.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/xsession.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xsession.nix)

## `xsession.initExtra`

Extra shell commands to run during initialization.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/xsession.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xsession.nix)

## `xsession.preferStatusNotifierItems`

Whether tray applets should prefer using the Status Notifier Items (SNI) protocol, commonly called App Indicators. Note, not all tray applets or status bars support SNI.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/xsession.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xsession.nix)

## `xsession.profileExtra`

Extra shell commands to run before session start.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/xsession.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xsession.nix)

## `xsession.profilePath`

Path, relative to `HOME`, where Home Manager should write the X profile script.

**Type:** `string`

**Default:**

```nix
".xprofile"
```

**Example:**

```nix
".xprofile-hm"
```

**Declared in:** [home-manager/modules/xsession.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xsession.nix)

## `xsession.scriptPath`

Path, relative to `HOME`, where Home Manager should write the X session script.

**Type:** `string`

**Default:**

```nix
".xsession"
```

**Example:**

```nix
".xsession-hm"
```

**Declared in:** [home-manager/modules/xsession.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xsession.nix)

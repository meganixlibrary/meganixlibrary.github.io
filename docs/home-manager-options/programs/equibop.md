---
title: "programs.equibop"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/equibop.html"
license: "MIT"
options: 6
---

# programs.equibop

## `programs.equibop.enable`

Whether to enable Custom Discord App aiming to give you better performance and improve linux support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/equibop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/equibop.nix)

## `programs.equibop.package`

The equibop package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.equibop
```

**Declared in:** [home-manager/modules/programs/equibop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/equibop.nix)

## `programs.equibop.equicord.extraQuickCss`

Additional CSS rules.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  /* disable webcam preview mirroring */
  .media-engine-video { transform: none; }
''
```

**Declared in:** [home-manager/modules/programs/equibop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/equibop.nix)

## `programs.equibop.equicord.settings`

Equicord settings written to `$XDG_CONFIG_HOME/equibop/settings/settings.json`. See <https://github.com/Equicord/Equicord/blob/main/src/api/Settings.ts> for available options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autoUpdate = false;
  autoUpdateNotification = false;
  disableMinSize = true;
  notifyAboutUpdates = false;
  plugins = {
    FakeNitro = {
      enabled = true;
    };
    MessageLogger = {
      enabled = true;
      ignoreSelf = true;
    };
  };
  useQuickCss = true;
}
```

**Declared in:** [home-manager/modules/programs/equibop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/equibop.nix)

## `programs.equibop.equicord.themes`

Themes to add for Equicord, they can be enabled by setting `programs.equibop.equicord.settings.enabledThemes` to `[ "THEME_NAME.css" ]`

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/equibop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/equibop.nix)

## `programs.equibop.settings`

Equibop settings written to `$XDG_CONFIG_HOME/equibop/settings.json`. See <https://github.com/Equicord/Equibop/blob/main/src/shared/settings.d.ts> for available options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  appBadge = false;
  arRPC = true;
  checkUpdates = false;
  customTitleBar = false;
  disableMinSize = true;
  minimizeToTray = false;
  tray = false;
  splashBackground = "#000000";
  splashColor = "#ffffff";
  splashTheming = true;
  staticTitle = true;
  hardwareAcceleration = true;
  discordBranch = "stable";
}
```

**Declared in:** [home-manager/modules/programs/equibop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/equibop.nix)

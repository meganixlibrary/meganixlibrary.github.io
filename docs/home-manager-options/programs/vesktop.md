---
title: "programs.vesktop"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/vesktop.html"
license: "MIT"
options: 9
---

# programs.vesktop

## `programs.vesktop.enable`

Whether to enable Alternative Discord client with Vencord built-in.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.package`

The vesktop package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.vesktop
```

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.mutableSettings`

Merge declarative settings into a writable JSON file during activation, preserving settings changed in the application. Declarative values take precedence; arrays are replaced rather than merged. Removing a declarative setting does not remove it from the file. Formatting is not preserved. Close Vesktop before activating to avoid concurrent writes.

When disabled, files byte-identical to the generated configuration are replaced with managed symlinks. Other files use normal collision handling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.settings`

Vesktop settings written to `$XDG_CONFIG_HOME/vesktop/settings.json`. See <https://github.com/Vencord/Vesktop/blob/main/src/shared/settings.d.ts> for available options.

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

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.vencord.extraQuickCss`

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

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.vencord.mutableSettings`

Merge declarative settings into a writable JSON file during activation, preserving settings changed in the application. Declarative values take precedence; arrays are replaced rather than merged. Removing a declarative setting does not remove it from the file. Formatting is not preserved. Close Vesktop before activating to avoid concurrent writes.

When disabled, files byte-identical to the generated configuration are replaced with managed symlinks. Other files use normal collision handling.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.vencord.settings`

Vencord settings written to `$XDG_CONFIG_HOME/vesktop/settings/settings.json`. See <https://github.com/Vendicated/Vencord/blob/main/src/api/Settings.ts> for available options.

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

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.vencord.themes`

Themes to add for Vencord, they can be enabled by setting `programs.vesktop.vencord.settings.enabledThemes` to `[ "THEME_NAME.css" ]`

**Type:** `attribute set of (strings concatenated with "\n" or absolute path)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

## `programs.vesktop.vencord.useSystem`

Whether to enable Vencord package from Nixpkgs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/vesktop](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/vesktop)

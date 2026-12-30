---
title: "programs.readest"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/readest.html"
license: "MIT"
options: 3
---

# programs.readest

## `programs.readest.enable`

Whether to enable Readest.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/readest.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readest.nix)

## `programs.readest.package`

The readest package to use. Set programs.readest.package to null on platforms where readest is not available

**Type:** `null or package`

**Default:**

```nix
pkgs.readest
```

**Declared in:** [home-manager/modules/programs/readest.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readest.nix)

## `programs.readest.settings`

Readest preferences to merge into its settings file in the app config directory: `$XDG_CONFIG_HOME/com.bilingify.readest/settings.json` on Linux or `~/Library/Application Support/com.bilingify.readest/settings.json` on Darwin.

Readest owns this file and may add or update values while it is running. Values declared here take precedence on Home Manager activation, while values not declared here are preserved.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  globalViewSettings = {
    defaultFontSize = 18;
    lineHeight = 1.5;
    theme = "dark";
  };
  libraryViewMode = "grid";
  telemetryEnabled = false;
}
```

**Declared in:** [home-manager/modules/programs/readest.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/readest.nix)

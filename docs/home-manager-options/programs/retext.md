---
title: "programs.retext"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/retext.html"
license: "MIT"
options: 3
---

# programs.retext

## `programs.retext.enable`

Whether to enable retext.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/retext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retext.nix)

## `programs.retext.package`

The retext package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.retext
```

**Declared in:** [home-manager/modules/programs/retext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retext.nix)

## `programs.retext.settings`

Configuration settings for retext. All the available options can be found here: <https://github.com/retext-project/retext/blob/master/configuration.md>.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ColorScheme = {
    htmlComments = "#abc";
    htmlSymbols = "#ff8800";
    htmlTags = "green";
  };
  General = {
    documentStatsEnabled = true;
    lineNumbersEnabled = true;
    relativeLineNumbers = true;
    useWebEngine = true;
  };
}
```

**Declared in:** [home-manager/modules/programs/retext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/retext.nix)

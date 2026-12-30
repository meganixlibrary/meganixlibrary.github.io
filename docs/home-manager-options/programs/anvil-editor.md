---
title: "programs.anvil-editor"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/anvil-editor.html"
license: "MIT"
options: 4
---

# programs.anvil-editor

## `programs.anvil-editor.enable`

Whether to enable anvil-editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anvil-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anvil-editor.nix)

## `programs.anvil-editor.package`

The anvil-editor package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.anvil-editor
```

**Declared in:** [home-manager/modules/programs/anvil-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anvil-editor.nix)

## `programs.anvil-editor.settings`

Configuration settings for anvil-editor. All available options can be found here: <https://anvil-editor.net/reference/config/#settingstoml>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  env = {
    BAR = "FOO";
    FOO = "BAR";
  };
  general = {
    exec = [
      "aad"
      "ado"
    ];
  };
  layout = {
    column-tag = "New Cut Paste Snarf Zerox Delcol";
  };
  typesetting = {
    replace-cr-with-tofu = false;
  };
}
```

**Declared in:** [home-manager/modules/programs/anvil-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anvil-editor.nix)

## `programs.anvil-editor.style`

Style settings for anvil-editor. All available options can be found here: <https://anvil-editor.net/reference/config/#stylejs>.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  BodyBgColor = "#17223b";
  GutterWidth = 14;
  ScrollBgColor = "#6b778d";
  ScrollFgColor = "#17223b";
  TagBgColor = "#263859";
  TagFgColor = "#fefefe";
  WinBorderColor = "#000000";
}
```

**Declared in:** [home-manager/modules/programs/anvil-editor.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anvil-editor.nix)

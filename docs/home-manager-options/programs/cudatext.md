---
title: "programs.cudatext"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/cudatext.html"
license: "MIT"
options: 7
---

# programs.cudatext

## `programs.cudatext.enable`

Whether to enable cudatext.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/cudatext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cudatext.nix)

## `programs.cudatext.package`

The cudatext package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.cudatext
```

**Declared in:** [home-manager/modules/programs/cudatext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cudatext.nix)

## `programs.cudatext.hotkeys`

Hotkeys for Cudatext. To see the available options, change the settings in the dialog "Help \| Command palette" and look at the changes in `settings/keys.json`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "116" = {
    name = "column select: page up";
    s1 = [ ];
  };
  "153" = {
    name = "delete char right (delete)";
    s1 = [
      "End"
    ];
  };
  "2823" = {
    name = "code tree: clear filter";
    s1 = [
      "Home"
    ];
  };
  "655464" = {
    name = "caret to line begin";
    s1 = [ ];
  };
  "655465" = {
    name = "caret to line end";
    s1 = [ ];
  };
}
```

**Declared in:** [home-manager/modules/programs/cudatext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cudatext.nix)

## `programs.cudatext.lexerHotkeys`

Hotkeys settings specific to each lexer.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  C = {
    "153" = {
      name = "delete char right (delete)";
      s1 = [
        "End"
      ];
    };
    "655465" = {
      name = "caret to line end";
      s1 = [ ];
    };
  };
  Python = {
    "2823" = {
      name = "code tree: clear filter";
      s1 = [
        "Home"
      ];
    };
    "655464" = {
      name = "caret to line begin";
      s1 = [ ];
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/cudatext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cudatext.nix)

## `programs.cudatext.lexerSettings`

User configuration settings specific to each lexer.

**Type:** `attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  C = {
    numbers_style = 2;
  };
  Python = {
    numbers_center = false;
    numbers_style = 1;
  };
  Rust = {
    numbers_center = false;
    numbers_for_carets = true;
    numbers_style = 2;
  };
}
```

**Declared in:** [home-manager/modules/programs/cudatext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cudatext.nix)

## `programs.cudatext.mutableSettings`

Whether to merge declared user settings, hotkeys and lexer settings into writable files during activation. Existing comments and trailing commas are accepted, but comments and formatting are lost when writing JSON. Declared values, including arrays, take precedence. Removing a declaration does not remove it from the file. Switching back to immutable settings only removes byte-identical files; changed files require backup or removal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/cudatext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cudatext.nix)

## `programs.cudatext.userSettings`

User configuration for Cudatext.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  numbers_center = false;
  numbers_for_carets = true;
  numbers_style = 2;
}
```

**Declared in:** [home-manager/modules/programs/cudatext.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cudatext.nix)

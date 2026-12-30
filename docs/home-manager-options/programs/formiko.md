---
title: "programs.formiko"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/formiko.html"
license: "MIT"
options: 3
---

# programs.formiko

## `programs.formiko.enable`

Whether to enable formiko.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/formiko.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/formiko.nix)

## `programs.formiko.package`

The formiko package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.formiko
```

**Declared in:** [home-manager/modules/programs/formiko.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/formiko.nix)

## `programs.formiko.settings`

Configuration settings for formiko. All the available options can be found by looking at ~/.config/formiko.ini.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  editor = {
    auto_indent = false;
    check_spelling = false;
    period_save = true;
  };
  main = {
    auto_scroll = true;
    parser = "json";
    preview = 0;
    writer = "tiny";
  };
}
```

**Declared in:** [home-manager/modules/programs/formiko.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/formiko.nix)

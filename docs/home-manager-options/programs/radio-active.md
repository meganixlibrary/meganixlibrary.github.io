---
title: "programs.radio-active"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/radio-active.html"
license: "MIT"
options: 4
---

# programs.radio-active

## `programs.radio-active.enable`

Whether to enable Enable installing radio-active and writing configuration file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/radio-active.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radio-active.nix)

## `programs.radio-active.package`

The radio-active package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.radio-active
```

**Declared in:** [home-manager/modules/programs/radio-active.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radio-active.nix)

## `programs.radio-active.aliases`

Key/value pairs where the key is name of radio station and value is URL.

**Type:** `attribute set of non-empty string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "Deep House Lounge" = "http://198.15.94.34:8006/stream";
}
```

**Declared in:** [home-manager/modules/programs/radio-active.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radio-active.nix)

## `programs.radio-active.settings`

Declare-able configurations for radio-active written to `$XDG_CONFIG_HOME/radio-active/configs.ini`.

**Type:** `attribute set of attribute set of (non-empty string or (nonnegative integer or floating point number, meaning >=0))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  AppConfig = {
    filepath = "/home/{user}/recordings/radioactive/";
    filetype = "mp3";
    filter = "none";
    limit = 41;
    loglevel = "debug";
    player = "ffplay";
    sort = "votes";
    volume = 68;
  };
}
```

**Declared in:** [home-manager/modules/programs/radio-active.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/radio-active.nix)

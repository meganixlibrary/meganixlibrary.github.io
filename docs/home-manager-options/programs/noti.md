---
title: "programs.noti"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/noti.html"
license: "MIT"
options: 3
---

# programs.noti

## `programs.noti.enable`

Whether to enable Noti.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/noti.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noti.nix)

## `programs.noti.package`

The noti package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.noti
```

**Declared in:** [home-manager/modules/programs/noti.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noti.nix)

## `programs.noti.settings`

Configuration written to `$XDG_CONFIG_HOME/noti/noti.yaml`.

See `noti.yaml(5)`. for the full list of options.

**Type:** `attribute set of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  say = {
    voice = "Alex";
  };
  slack = {
    channel = "@jaime";
    token = "1234567890abcdefg";
  };
}
```

**Declared in:** [home-manager/modules/programs/noti.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/noti.nix)

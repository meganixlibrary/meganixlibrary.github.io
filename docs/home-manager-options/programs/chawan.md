---
title: "programs.chawan"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/chawan.html"
license: "MIT"
options: 3
---

# programs.chawan

## `programs.chawan.enable`

Whether to enable chawan, A TUI web browser.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/chawan.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chawan.nix)

## `programs.chawan.package`

The chawan package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.chawan
```

**Declared in:** [home-manager/modules/programs/chawan.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chawan.nix)

## `programs.chawan.settings`

Configuration options for chawan.

See `cha-config(5)`

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  buffer = {
    autofocus = true;
    images = true;
  };
  page = {
    C-k = "() => pager.load('ddg:')";
  };
}
```

**Declared in:** [home-manager/modules/programs/chawan.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/chawan.nix)

---
title: "programs.tofi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/tofi.html"
license: "MIT"
options: 3
---

# programs.tofi

## `programs.tofi.enable`

Whether to enable Tofi, a tiny dynamic menu for Wayland.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/tofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tofi.nix)

## `programs.tofi.package`

The tofi package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.tofi
```

**Declared in:** [home-manager/modules/programs/tofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tofi.nix)

## `programs.tofi.settings`

Settings to be written to the Tofi configuration file.

See <https://github.com/philj56/tofi/blob/master/doc/config> for the full list of options.

**Type:** `attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  background-color = "#000000";
  border-width = 0;
  font = "monospace";
  height = "100%";
  num-results = 5;
  outline-width = 0;
  padding-left = "35%";
  padding-top = "35%";
  result-spacing = 25;
  width = "100%";
}
```

**Declared in:** [home-manager/modules/programs/tofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/tofi.nix)

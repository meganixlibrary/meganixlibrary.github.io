---
title: "programs.matplotlib"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/matplotlib.html"
license: "MIT"
options: 3
---

# programs.matplotlib

## `programs.matplotlib.enable`

Whether to enable matplotlib, a plotting library for python.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/matplotlib.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/matplotlib.nix)

## `programs.matplotlib.config`

Add terms to the `matplotlibrc` file to control the default matplotlib behavior.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  axes = {
    edgecolor = "FF9900";
    facecolor = "black";
    grid = true;
  };
  backend = "Qt5Agg";
  grid = {
    color = "FF9900";
  };
}
```

**Declared in:** [home-manager/modules/programs/matplotlib.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/matplotlib.nix)

## `programs.matplotlib.extraConfig`

Additional commands for matplotlib that will be added to the `matplotlibrc` file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/matplotlib.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/matplotlib.nix)

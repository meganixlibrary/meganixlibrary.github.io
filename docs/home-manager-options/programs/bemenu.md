---
title: "programs.bemenu"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/bemenu.html"
license: "MIT"
options: 3
---

# programs.bemenu

## `programs.bemenu.enable`

Whether to enable bemenu.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/bemenu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bemenu.nix)

## `programs.bemenu.package`

The bemenu package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.bemenu
```

**Declared in:** [home-manager/modules/programs/bemenu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bemenu.nix)

## `programs.bemenu.settings`

Configuration options for bemenu. See `bemenu(1)`.

**Type:** `attribute set of (string or signed integer or floating point number or boolean)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  line-height = 28;
  prompt = "open";
  ignorecase = true;
  fb = "#1e1e2e";
  ff = "#cdd6f4";
  nb = "#1e1e2e";
  nf = "#cdd6f4";
  tb = "#1e1e2e";
  hb = "#1e1e2e";
  tf = "#f38ba8";
  hf = "#f9e2af";
  af = "#cdd6f4";
  ab = "#1e1e2e";
  width-factor = 0.3;
}
```

**Declared in:** [home-manager/modules/programs/bemenu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/bemenu.nix)

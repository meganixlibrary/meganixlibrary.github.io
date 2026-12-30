---
title: "programs.wofi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/wofi.html"
license: "MIT"
options: 4
---

# programs.wofi

## `programs.wofi.enable`

Whether to enable wofi: a launcher/menu program for wlroots based wayland compositors such as sway.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/wofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wofi.nix)

## `programs.wofi.package`

The wofi package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wofi
```

**Declared in:** [home-manager/modules/programs/wofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wofi.nix)

## `programs.wofi.settings`

Configuration options for wofi. See `wofi(5)`.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  allow_markup = true;
  location = "bottom-right";
  width = 250;
}
```

**Declared in:** [home-manager/modules/programs/wofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wofi.nix)

## `programs.wofi.style`

CSS style for wofi to use as a stylesheet. See `wofi(7)`

**Type:** `null or strings concatenated with "\n" or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
''
  * {
      font-family: monospace;
  }
  
  window {
      background-color: #7c818c;
  }
''
```

**Declared in:** [home-manager/modules/programs/wofi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wofi.nix)

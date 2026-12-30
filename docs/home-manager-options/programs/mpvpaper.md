---
title: "programs.mpvpaper"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/mpvpaper.html"
license: "MIT"
options: 4
---

# programs.mpvpaper

## `programs.mpvpaper.enable`

Whether to enable mpvpaper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/mpvpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpvpaper.nix)

## `programs.mpvpaper.package`

The mpvpaper package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mpvpaper
```

**Declared in:** [home-manager/modules/programs/mpvpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpvpaper.nix)

## `programs.mpvpaper.pauseList`

List of program names that will cause mpvpaper to pause. Programs must be separated by spaces or newlines.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  firefox
  steam
  obs
''
```

**Declared in:** [home-manager/modules/programs/mpvpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpvpaper.nix)

## `programs.mpvpaper.stopList`

List of program names that will cause mpvpaper to stop. Programs must be separated by spaces or newlines.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  firefox
  steam
  obs
''
```

**Declared in:** [home-manager/modules/programs/mpvpaper.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/mpvpaper.nix)

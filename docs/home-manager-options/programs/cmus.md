---
title: "programs.cmus"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/cmus.html"
license: "MIT"
options: 4
---

# programs.cmus

## `programs.cmus.enable`

Whether to enable Enable cmus, the music player..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/cmus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cmus.nix)

## `programs.cmus.package`

The cmus package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.cmus
```

**Declared in:** [home-manager/modules/programs/cmus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cmus.nix)

## `programs.cmus.extraConfig`

Extra configuration to add to cmus `rc`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  set audio_backend = "mpd"
  set status_display = "default"
''
```

**Declared in:** [home-manager/modules/programs/cmus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cmus.nix)

## `programs.cmus.theme`

Select color theme. A list of available color themes can be found here: <https://github.com/cmus/cmus/tree/master/data>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"gruvbox"
```

**Declared in:** [home-manager/modules/programs/cmus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/cmus.nix)

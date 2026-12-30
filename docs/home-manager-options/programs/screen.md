---
title: "programs.screen"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/screen.html"
license: "MIT"
options: 3
---

# programs.screen

## `programs.screen.enable`

Whether to enable screen.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/screen.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/screen.nix)

## `programs.screen.package`

The screen package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.screen
```

**Declared in:** [home-manager/modules/programs/screen.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/screen.nix)

## `programs.screen.screenrc`

Config file for GNU Screen. All the details can be found here: <https://www.gnu.org/software/screen/manual/screen.html>.

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  screen -t rtorrent rtorrent
  screen -t irssi irssi
  screen -t centerim centerim
  screen -t ncmpc ncmpc -c
  screen -t bash4
  screen -t bash5
  screen -t bash6
  screen -t bash7
  screen -t bash8
  screen -t bash9
  altscreen on
  term screen-256color
  bind ',' prev
  bind '.' next
''
```

**Declared in:** [home-manager/modules/programs/screen.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/screen.nix)

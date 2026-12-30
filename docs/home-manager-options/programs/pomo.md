---
title: "programs.pomo"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pomo.html"
license: "MIT"
options: 3
---

# programs.pomo

## `programs.pomo.enable`

Whether to enable pomo, a TUI Pomodoro timer with ASCII Art, progress bar, desktop notifications, and productivity stats. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pomo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pomo.nix)

## `programs.pomo.package`

The pomo package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pomo
```

**Declared in:** [home-manager/modules/programs/pomo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pomo.nix)

## `programs.pomo.settings`

Configuration written to `$HOME/.config/pomo/pomo.yml` See <https://github.com/Bahaaio/pomo/blob/main/pomo.yaml>

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  asciiArt = {
    color = "#5A56E0";
    enabled = true;
    font = "mono12";
  };
  onSessionEnd = "ask";
  work = {
    duration = "25m";
    notification = {
      enabled = true;
      message = "time to take a break";
      title = "work finished 🎉";
      urgent = false;
    };
    title = "work session";
  };
}
```

**Declared in:** [home-manager/modules/programs/pomo.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pomo.nix)

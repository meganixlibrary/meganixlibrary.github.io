---
title: "programs.asciinema"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/asciinema.html"
license: "MIT"
options: 3
---

# programs.asciinema

## `programs.asciinema.enable`

Whether to enable Enable installing asciinema and writing configuration file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/asciinema.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/asciinema.nix)

## `programs.asciinema.package`

The asciinema package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.asciinema
```

**Declared in:** [home-manager/modules/programs/asciinema.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/asciinema.nix)

## `programs.asciinema.settings`

Declare-able configurations for asciinema written to `$XDG_CONFIG_HOME/asciinema/config.toml`.

Check official docs for available configurations; https://docs.asciinema.org/manual/cli/configuration/v3/#config-file

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  notifications = {
    command = "tmux display-message \"$TEXT\"";
    enable = false;
  };
  playback = {
    next_marker_key = "m";
    pause_key = "^p";
    speed = 2;
    step_key = "s";
  };
  server = {
    url = "https://asciinema.example.com";
  };
  session = {
    add_marker_key = "^x";
    capture_env = "SHELL,TERM,USER";
    capture_input = true;
    command = "/run/current-system/sw/bin/bash -l";
    idle_time_limit = 2;
    pause_key = "^p";
    prefix_key = "^a";
  };
}
```

**Declared in:** [home-manager/modules/programs/asciinema.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/asciinema.nix)

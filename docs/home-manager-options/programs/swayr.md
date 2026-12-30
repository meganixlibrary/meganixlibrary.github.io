---
title: "programs.swayr"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/swayr.html"
license: "MIT"
options: 6
---

# programs.swayr

## `programs.swayr.enable`

Whether to enable the swayr service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/swayr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayr.nix)

## `programs.swayr.package`

The swayr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.swayr
```

**Declared in:** [home-manager/modules/programs/swayr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayr.nix)

## `programs.swayr.extraConfig`

Extra configuration lines to append to the swayr configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/swayr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayr.nix)

## `programs.swayr.settings`

Configuration included in `config.toml`. For available options see <https://git.sr.ht/~tsdh/swayr#swayr-configuration>

**Type:** `null or TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
menu = {
  executable = "${pkgs.wofi}/bin/wofi";
  args = [
    "--show=dmenu"
    "--allow-markup"
    "--allow-images"
    "--insensitive"
    "--cache-file=/dev/null"
    "--parse-search"
    "--height=40%"
    "--prompt={prompt}"
  ];
};

format = {
  output_format = "{indent}<b>Output {name}</b>    <span alpha=\"20000\">({id})</span>";
  workspace_format = "{indent}<b>Workspace {name} [{layout}]</b> on output {output_name}    <span alpha=\"20000\">({id})</span>";
  container_format = "{indent}<b>Container [{layout}]</b> <i>{marks}</i> on workspace {workspace_name}    <span alpha=\"20000\">({id})</span>";
  window_format = "img:{app_icon}:text:{indent}<i>{app_name}</i> — {urgency_start}<b>“{title}”</b>{urgency_end} <i>{marks}</i> on workspace {workspace_name} / {output_name}    <span alpha=\"20000\">({id})</span>";
  indent = "    ";
  urgency_start = "<span background=\"darkred\" foreground=\"yellow\">";
  urgency_end = "</span>";
  html_escape = true;
};

layout = {
  auto_tile = false;
  auto_tile_min_window_width_per_output_width = [
    [ 800 400 ]
    [ 1024 500 ]
    [ 1280 600 ]
    [ 1400 680 ]
    [ 1440 700 ]
    [ 1600 780 ]
    [ 1680 780 ]
    [ 1920 920 ]
    [ 2048 980 ]
    [ 2560 1000 ]
    [ 3440 1200 ]
    [ 3840 1280 ]
    [ 4096 1400 ]
    [ 4480 1600 ]
    [ 7680 2400 ]
  ];
};

focus = {
  lockin_delay = 750;
};

misc = {
  seq_inhibit = false;
};
```

**Declared in:** [home-manager/modules/programs/swayr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayr.nix)

## `programs.swayr.systemd.enable`

Whether to enable swayr systemd integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/swayr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayr.nix)

## `programs.swayr.systemd.target`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Declared in:** [home-manager/modules/programs/swayr.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayr.nix)

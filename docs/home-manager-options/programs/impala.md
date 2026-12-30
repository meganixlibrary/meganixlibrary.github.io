---
title: "programs.impala"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/impala.html"
license: "MIT"
options: 3
---

# programs.impala

## `programs.impala.enable`

Whether to enable impala, a TUI for iwd network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/impala.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/impala.nix)

## `programs.impala.package`

The impala package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.impala
```

**Declared in:** [home-manager/modules/programs/impala.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/impala.nix)

## `programs.impala.settings`

Settings writteng to `XDG_CONFIG_HOME/impala/config.toml`.

See <https://github.com/pythops/impala#%EF%B8%8Fcustom-keybindings-and-themes> for more configuration options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  access_point = {
    start = "n";
    stop = "x";
  };
  ascii = false;
  device = {
    infos = "i";
    toggle_power = "o";
  };
  esc_quit = false;
  mode = "station";
  station = {
    known_network = {
      remove = "d";
      share = "p";
      show_all = "a";
      toggle_autoconnect = "t";
    };
    new_network = {
      connect_hidden = "";
      show_all = "a";
    };
    toggle_scanning = "s";
  };
  switch = "r";
  theme = {
    background = "dark gray";
    border = "green";
    error_color = "red";
    hidden_color = "dark gray";
    info_color = "green";
    text_color = "white";
    warning_color = "yellow";
  };
}
```

**Declared in:** [home-manager/modules/programs/impala.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/impala.nix)

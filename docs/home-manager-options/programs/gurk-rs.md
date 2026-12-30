---
title: "programs.gurk-rs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gurk-rs.html"
license: "MIT"
options: 3
---

# programs.gurk-rs

## `programs.gurk-rs.enable`

Whether to enable gurk-rs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gurk-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gurk-rs.nix)

## `programs.gurk-rs.package`

The gurk-rs package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gurk-rs
```

**Declared in:** [home-manager/modules/programs/gurk-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gurk-rs.nix)

## `programs.gurk-rs.settings`

Configuration written to `$XDG_CONFIG_HOME/gurk/gurk.toml` or `Library/Application Support/gurk/gurk.toml`. Options are declared at <https://github.com/boxdot/gurk-rs/blob/main/src/config.rs>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  bell = true;
  colored_messages = false;
  data_dir = "/home/USERNAME/.local/share/gurk/signal-db";
  default_keybindings = true;
  first_name_only = false;
  keybindings = { };
  notifications = true;
  show_receipts = true;
  user = {
    name = "MYNAME";
    phone_number = "MYNUMBER";
  };
}
```

**Declared in:** [home-manager/modules/programs/gurk-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gurk-rs.nix)

---
title: "programs.clock-rs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/clock-rs.html"
license: "MIT"
options: 3
---

# programs.clock-rs

## `programs.clock-rs.enable`

Whether to enable clock-rs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/clock-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/clock-rs.nix)

## `programs.clock-rs.package`

The clock-rs package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.clock-rs
```

**Declared in:** [home-manager/modules/programs/clock-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/clock-rs.nix)

## `programs.clock-rs.settings`

The configuration file to be used for clock-rs

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
general = {
  color = "magenta";
  interval = 250;
  blink = true;
  bold = true;
};

position = {
  horizontal = "start";
  vertical = "end";
};

date = {
  fmt = "%A, %B %d, %Y";
  use_12h = true;
  utc = true;
  hide_seconds = true;
};
```

**Declared in:** [home-manager/modules/programs/clock-rs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/clock-rs.nix)

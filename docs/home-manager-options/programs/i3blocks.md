---
title: "programs.i3blocks"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/i3blocks.html"
license: "MIT"
options: 3
---

# programs.i3blocks

## `programs.i3blocks.enable`

Whether to enable i3blocks i3 status command scheduler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/i3blocks.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3blocks.nix)

## `programs.i3blocks.package`

The i3blocks package to use.

**Type:** `package`

**Default:**

```nix
pkgs.i3blocks
```

**Declared in:** [home-manager/modules/programs/i3blocks.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3blocks.nix)

## `programs.i3blocks.bars`

Configuration written to i3blocks config

**Type:** `attribute set of (DAG of attribute set of (INI atom (null, int, bool, string, or float)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  top = {
    # The title block
    title = {
      interval = "persist";
      command = "xtitle -s";
    };
  };
  bottom = {
    time = {
      command = "date +%r";
      interval = 1;
    };
    # Make sure this block comes after the time block
    date = lib.hm.dag.entryAfter [ "time" ] {
      command = "date +%d";
      interval = 5;
    };
    # And this block after the example block
    example = lib.hm.dag.entryAfter [ "date" ] {
      command = "echo hi $(date +%s)";
      interval = 3;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/i3blocks.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/i3blocks.nix)

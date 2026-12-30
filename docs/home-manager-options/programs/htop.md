---
title: "programs.htop"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/htop.html"
license: "MIT"
options: 3
---

# programs.htop

## `programs.htop.enable`

Whether to enable htop.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/htop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/htop.nix)

## `programs.htop.package`

The htop package to use.

**Type:** `package`

**Default:**

```nix
pkgs.htop
```

**Declared in:** [home-manager/modules/programs/htop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/htop.nix)

## `programs.htop.settings`

Configuration options to add to `$XDG_CONFIG_HOME/htop/htoprc`.

**Type:** `attribute set of (boolean or signed integer or string or list of (signed integer or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  color_scheme = 6;
  cpu_count_from_one = 0;
  delay = 15;
  fields = with config.lib.htop.fields; [
    PID
    USER
    PRIORITY
    NICE
    M_SIZE
    M_RESIDENT
    M_SHARE
    STATE
    PERCENT_CPU
    PERCENT_MEM
    TIME
    COMM
  ];
  highlight_base_name = 1;
  highlight_megabytes = 1;
  highlight_threads = 1;
} // (with config.lib.htop; leftMeters [
  (bar "AllCPUs2")
  (bar "Memory")
  (bar "Swap")
  (text "Zram")
]) // (with config.lib.htop; rightMeters [
  (text "Tasks")
  (text "LoadAverage")
  (text "Uptime")
  (text "Systemd")
]);
```

**Declared in:** [home-manager/modules/programs/htop.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/htop.nix)

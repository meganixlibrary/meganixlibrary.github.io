---
title: "services.taskwarrior-sync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/taskwarrior-sync.html"
license: "MIT"
options: 3
---

# services.taskwarrior-sync

## `services.taskwarrior-sync.enable`

Whether to enable Taskwarrior periodic sync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/taskwarrior-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/taskwarrior-sync.nix)

## `services.taskwarrior-sync.package`

The taskwarrior2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.taskwarrior2
```

**Example:**

```nix
pkgs.taskwarrior3
```

**Declared in:** [home-manager/modules/services/taskwarrior-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/taskwarrior-sync.nix)

## `services.taskwarrior-sync.frequency`

How often to run `taskwarrior sync`. This value is passed to the systemd timer configuration as the `OnCalendar` option. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"*:0/5"
```

**Declared in:** [home-manager/modules/services/taskwarrior-sync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/taskwarrior-sync.nix)

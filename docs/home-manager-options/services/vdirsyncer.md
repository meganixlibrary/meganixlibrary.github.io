---
title: "services.vdirsyncer"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/vdirsyncer.html"
license: "MIT"
options: 5
---

# services.vdirsyncer

## `services.vdirsyncer.enable`

Whether to enable vdirsyncer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/vdirsyncer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/vdirsyncer.nix)

## `services.vdirsyncer.package`

The vdirsyncer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vdirsyncer
```

**Declared in:** [home-manager/modules/services/vdirsyncer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/vdirsyncer.nix)

## `services.vdirsyncer.configFile`

Optional configuration file to link to use instead of the default file (`$XDG_CONFIG_HOME/vdirsyncer/config`).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/vdirsyncer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/vdirsyncer.nix)

## `services.vdirsyncer.frequency`

How often to run vdirsyncer. This value is passed to the systemd timer configuration as the onCalendar option. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"*:0/5"
```

**Declared in:** [home-manager/modules/services/vdirsyncer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/vdirsyncer.nix)

## `services.vdirsyncer.verbosity`

Whether vdirsyncer should produce verbose output.

**Type:** `null or one of "CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/vdirsyncer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/vdirsyncer.nix)

---
title: "services.recoll"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/recoll.html"
license: "MIT"
options: 5
---

# services.recoll

## `services.recoll.enable`

Whether to enable Recoll file index service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/recoll.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/recoll.nix)

## `services.recoll.package`

The recoll package to use.

**Type:** `package`

**Default:**

```nix
pkgs.recoll
```

**Example:**

```nix
(pkgs.recoll.override { withGui = false; })
```

**Declared in:** [home-manager/modules/services/recoll.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/recoll.nix)

## `services.recoll.configDir`

The directory to contain Recoll configuration files. This will be set as `RECOLL_CONFDIR`.

**Type:** `string`

**Default:**

```nix
${config.home.homeDirectory}/.recoll
```

**Example:**

```nix
${config.xdg.configHome}/recoll
```

**Declared in:** [home-manager/modules/services/recoll.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/recoll.nix)

## `services.recoll.settings`

The configuration to be written at `$RECOLL_CONFDIR/recoll.conf`.

See `recoll.conf(5)` for more details about the configuration.

**Type:** `attribute set of (Recoll config value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  loglevel = 5;
  nocjk = true;
  topdirs = [
    "~/Downloads"
    "~/Documents"
    "~/projects"
  ];
  "~/Downloads" = {
    "skippedNames+" = [
      "*.iso"
    ];
  };
  "~/projects" = {
    "skippedNames+" = [
      "node_modules"
      "target"
      "result"
    ];
  };
}
```

**Declared in:** [home-manager/modules/services/recoll.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/recoll.nix)

## `services.recoll.startAt`

When or how often the periodic update should run. Must be the format described from [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"hourly"
```

**Example:**

```nix
"00/2:00"
```

**Declared in:** [home-manager/modules/services/recoll.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/recoll.nix)

---
title: "services.mbsync"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mbsync.html"
license: "MIT"
options: 7
---

# services.mbsync

## `services.mbsync.enable`

Whether to enable mbsync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mbsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mbsync.nix)

## `services.mbsync.package`

The isync package to use.

**Type:** `package`

**Default:**

```nix
pkgs.isync
```

**Declared in:** [home-manager/modules/services/mbsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mbsync.nix)

## `services.mbsync.configFile`

Optional configuration file to link to use instead of the default file (`~/.mbsyncrc`).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/mbsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mbsync.nix)

## `services.mbsync.frequency`

How often to run mbsync. This value is passed to the systemd timer configuration as the onCalendar option. See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"*:0/5"
```

**Declared in:** [home-manager/modules/services/mbsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mbsync.nix)

## `services.mbsync.postExec`

An optional command to run after mbsync executes successfully. This is useful for running mailbox indexing tools.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"\${pkgs.mu}/bin/mu index"
```

**Declared in:** [home-manager/modules/services/mbsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mbsync.nix)

## `services.mbsync.preExec`

An optional command to run before mbsync executes. This is useful for creating the directories mbsync is going to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"mkdir -p %h/mail"
```

**Declared in:** [home-manager/modules/services/mbsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mbsync.nix)

## `services.mbsync.verbose`

Whether mbsync should produce verbose output.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mbsync.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mbsync.nix)

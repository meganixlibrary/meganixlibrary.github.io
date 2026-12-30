---
title: "systemd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/systemd.html"
license: "MIT"
options: 39
---

# systemd

## `systemd.user.enable`

Whether to enable the user systemd service manager.

**Type:** `boolean`

**Default:**

```nix
pkgs.stdenv.hostPlatform.isLinux
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.packages`

Packages providing systemd user units.

This is the Home Manager equivalent of NixOS’s `systemd.packages` option.

Files in `«pkg»/share/systemd/user` will be included in the user’s `$XDG_DATA_HOME/systemd/user` directory.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.automounts`

Definition of systemd per-user automount units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in [`systemd.automount(5)`](https://www.freedesktop.org/software/systemd/man/systemd.automount.html).

**Type:** `attribute set of (open submodule of systemd automount unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  automount-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Automount = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.automounts.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.automounts.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-automount.automount"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.mounts`

Definition of systemd per-user mount units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in [`systemd.mount(5)`](https://www.freedesktop.org/software/systemd/man/systemd.mount.html).

**Type:** `attribute set of (open submodule of systemd mount unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  mount-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Mount = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.mounts.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.mounts.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-mount.mount"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.paths`

Definition of systemd per-user path units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in [`systemd.path(5)`](https://www.freedesktop.org/software/systemd/man/systemd.path.html).

**Type:** `attribute set of (open submodule of systemd path unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  path-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Path = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.paths.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.paths.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-path.path"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services`

Definition of systemd per-user service units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in [`systemd.service(5)`](https://www.freedesktop.org/software/systemd/man/systemd.service.html).

**Type:** `attribute set of (open submodule of systemd service unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  service-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Service = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services.<name>.Service.Environment`

Environment variables available to executed processes.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "VAR1=foo"
  "VAR2=\"bar baz\""
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services.<name>.Service.ExecStart`

Command that is executed when this service is started.

**Type:** `package or string or list of (package or string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"/absolute/path/to/command arg1 arg2"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-service.service"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services.<name>.Unit.X-Reload-Triggers`

List of free form strings that can be used to trigger a service reload during Home Manager activation.

**Type:** `list of (package or string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ config.xdg.configFile."service.conf".source ]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services.<name>.Unit.X-Restart-Triggers`

List of free form strings that can be used to trigger a service restart during Home Manager activation.

**Type:** `list of (package or string)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ config.xdg.configFile."service.conf".source ]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.services.<name>.Unit.X-SwitchMethod`

The preferred method to use when switching from an old to a new version of this service.

**Type:** `one of <null>, "reload", "restart", "stop-start", "keep-old"`

**Default:**

```nix
null
```

**Example:**

```nix
[ "${config.xdg.configFile."service.conf".source}" ]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.servicesStartTimeoutMs`

How long to wait for started services to fail until their start is considered successful. The value 0 indicates no timeout.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.sessionVariables`

Environment variables that will be set for the user session. The variable values must be as described in `environment.d(5)`.

**Type:** `attribute set of (signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  EDITOR = "vim";
}
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.settings`

Extra config options for user session service manager. See [`systemd-user.conf(5)`](https://www.freedesktop.org/software/systemd/man/systemd-user.conf.html) for available options.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Manager = {
    DefaultCPUAccounting = true;
  };
}
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.settings.Manager.DefaultEnvironment`

Configures environment variables passed to all executed processes.

**Type:** `attribute set of (null or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PATH = "%u/bin:%u/.cargo/bin";
}
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.settings.Manager.ManagerEnvironment`

Sets environment variables just for the manager process itself.

**Type:** `attribute set of (null or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PATH = "%u/bin:%u/.cargo/bin";
}
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.slices`

Definition of systemd per-user slice units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in [`systemd.slice(5)`](https://www.freedesktop.org/software/systemd/man/systemd.slice.html).

**Type:** `attribute set of (open submodule of systemd slice unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  slice-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Slice = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.slices.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.slices.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-slice.slice"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.sockets`

Definition of systemd per-user socket units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in [`systemd.socket(5)`](https://www.freedesktop.org/software/systemd/man/systemd.socket.html).

**Type:** `attribute set of (open submodule of systemd socket unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  socket-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Socket = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.sockets.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.sockets.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-socket.socket"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.startServices`

Whether new or changed services that are wanted by active targets should be started. Additionally, stop obsolete services from the previous generation.

The alternatives are

- `suggest` (or `false`)

  Use a very simple shell script to print suggested `systemctl` commands to run. You will have to manually run those commands after the switch.

- `sd-switch` (or `true`)

  Use sd-switch, a tool that determines the necessary changes and automatically apply them.

**Type:** `boolean or one of "suggest", "sd-switch"`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.systemctlPath`

Absolute path to the `systemctl` tool. This option may need to be set if running Home Manager on a non-NixOS distribution.

**Type:** `string`

**Default:**

```nix
"${pkgs.systemd}/bin/systemctl"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.targets`

Definition of systemd per-user target units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in `systemd.target(5)`.

**Type:** `attribute set of (open submodule of systemd target unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  target-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Target = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.targets.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.targets.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-target.target"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.timers`

Definition of systemd per-user timer units. Attributes are merged recursively.

Note that the attributes follow the capitalization and naming used by systemd. More details can be found in [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html).

**Type:** `attribute set of (open submodule of systemd timer unit configuration)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  timer-name = {
    Unit = {
      Description = "Example description";
      Documentation = [ "man:example(1)" "man:example(5)" ];
    };

    Timer = {
      …
    };
  };
};
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.timers.<name>.Unit.Description`

A short human-readable label of the unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"My daily database backup"
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.timers.<name>.Unit.Documentation`

List of URIs referencing documentation for the unit.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "my-timer.timer"
]
```

**Declared in:** [home-manager/modules/systemd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/systemd.nix)

## `systemd.user.tmpfiles.rules`

Rules for creating and cleaning up temporary files automatically. See [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html) for the exact format.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "L /home/user/Documents - - - - /mnt/data/Documents"
]
```

**Declared in:** [home-manager/modules/misc/tmpfiles.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/tmpfiles.nix)

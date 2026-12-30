---
title: "systemd.user"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.user"
license: "MIT"
options: 95
---

# systemd.user

**Parts of this page:**

- [systemd.user.services](user/services.md): 43 options
- [systemd.user.sockets](user/sockets.md): 29 options
- [systemd.user.timers](user/timers.md): 27 options

## `systemd.user.generators`

Definition of systemd generators; see `systemd.generator(5)`.

For each `NAME = VALUE` pair of the attrSet, a link is generated from `/etc/systemd/user-generators/NAME` to `VALUE`.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  systemd-gpt-auto-generator = "/dev/null";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths`

Definition of systemd per-user path units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.enable`

If set to false, this unit will be a symlink to /dev/null. This is primarily useful to prevent specific template instances (e.g. `serial-getty@ttyS0`) from being started. Note that `enable=true` does not make a unit start by default at boot; if you want that, see `wantedBy`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.after`

If the specified units are started at the same time as this unit, delay this unit until they have started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.aliases`

Aliases of that unit.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.before`

If the specified units are started at the same time as this unit, delay them until this unit has started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.bindsTo`

Like ‘requires’, but in addition, if the specified units unexpectedly disappear, this unit will be stopped as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.conflicts`

If the specified units are started, then this unit is stopped and vice versa.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.description`

Description of this unit used in systemd messages and progress indicators.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.documentation`

A list of URIs referencing documentation for this unit or its configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.name`

The name of this systemd unit, including its extension. This can be used to refer to this unit from other systemd units.

**Type:** `string`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.onFailure`

A list of one or more units that are activated when this unit enters the "failed" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.onSuccess`

A list of one or more units that are activated when this unit enters the "inactive" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.overrideStrategy`

Defines how unit configuration is provided for systemd:

`asDropinIfExists` creates a unit file when no unit file is provided by the package otherwise it creates a drop-in file named `overrides.conf`.

`asDropin` creates a drop-in file named `overrides.conf`. Mainly needed to define instances for systemd template units (e.g. `systemd-nspawn@mycontainer.service`).

See also [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html).

**Type:** `one of "asDropinIfExists", "asDropin"`

**Default:**

```nix
"asDropinIfExists"
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.partOf`

If the specified units are stopped or restarted, then this unit is stopped or restarted as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.pathConfig`

Each attribute in this set specifies an option in the `[Path]` section of the unit. See [`systemd.path(5)`](https://www.freedesktop.org/software/systemd/man/systemd.path.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PathChanged = "/some/path";
  Unit = "changedpath.service";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.reloadTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be reloaded. If anything but a reload trigger changes in the unit file, the unit will be restarted instead.

**Type:** `list of (systemd option)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.requiredBy`

Units that require (i.e. depend on and need to go down with) this unit. As discussed in the `wantedBy` option description this also creates `.requires` symlinks automatically.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.requires`

Start the specified units when this unit is started, and stop this unit when the specified units are stopped or fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.requisite`

Similar to requires. However if the units listed are not started, they will not be started and the transaction will fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.restartTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be restarted.

**Type:** `list of unspecified value`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.startLimitBurst`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.startLimitIntervalSec`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.unitConfig`

Each attribute in this set specifies an option in the `[Unit]` section of the unit. See [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RequiresMountsFor = "/data";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.upheldBy`

Keep this unit running as long as the listed units are running. This is a continuously enforced version of wantedBy.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.upholds`

Keeps the specified running while this unit is running. A continuous version of `wants`.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.wantedBy`

Units that want (i.e. depend on) this unit. The default method for starting a unit by default at boot time is to set this option to `["multi-user.target"]` for system services. Likewise for user units (`systemd.user.<name>.*`) set it to `["default.target"]` to make a unit start by default when the user `<name>` logs on.

This option creates a `.wants` symlink in the given target that exists statelessly without the need for running `systemctl enable`. The `[Install]` section described in [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) however is not supported because it is a stateful process that does not fit well into the NixOS design.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.paths.<name>.wants`

Start the specified units when this unit is started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.settings.Manager`

Settings for systemd user instances. See [`systemd-user.conf(5)`](https://www.freedesktop.org/software/systemd/man/systemd-user.conf.html) for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DefaultTimeoutStartSec = 60;
}
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices`

Definition of systemd per-user slice units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.enable`

If set to false, this unit will be a symlink to /dev/null. This is primarily useful to prevent specific template instances (e.g. `serial-getty@ttyS0`) from being started. Note that `enable=true` does not make a unit start by default at boot; if you want that, see `wantedBy`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.after`

If the specified units are started at the same time as this unit, delay this unit until they have started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.aliases`

Aliases of that unit.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.before`

If the specified units are started at the same time as this unit, delay them until this unit has started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.bindsTo`

Like ‘requires’, but in addition, if the specified units unexpectedly disappear, this unit will be stopped as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.conflicts`

If the specified units are started, then this unit is stopped and vice versa.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.description`

Description of this unit used in systemd messages and progress indicators.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.documentation`

A list of URIs referencing documentation for this unit or its configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.name`

The name of this systemd unit, including its extension. This can be used to refer to this unit from other systemd units.

**Type:** `string`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.onFailure`

A list of one or more units that are activated when this unit enters the "failed" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.onSuccess`

A list of one or more units that are activated when this unit enters the "inactive" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.overrideStrategy`

Defines how unit configuration is provided for systemd:

`asDropinIfExists` creates a unit file when no unit file is provided by the package otherwise it creates a drop-in file named `overrides.conf`.

`asDropin` creates a drop-in file named `overrides.conf`. Mainly needed to define instances for systemd template units (e.g. `systemd-nspawn@mycontainer.service`).

See also [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html).

**Type:** `one of "asDropinIfExists", "asDropin"`

**Default:**

```nix
"asDropinIfExists"
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.partOf`

If the specified units are stopped or restarted, then this unit is stopped or restarted as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.reloadTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be reloaded. If anything but a reload trigger changes in the unit file, the unit will be restarted instead.

**Type:** `list of (systemd option)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.requiredBy`

Units that require (i.e. depend on and need to go down with) this unit. As discussed in the `wantedBy` option description this also creates `.requires` symlinks automatically.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.requires`

Start the specified units when this unit is started, and stop this unit when the specified units are stopped or fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.requisite`

Similar to requires. However if the units listed are not started, they will not be started and the transaction will fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.restartTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be restarted.

**Type:** `list of unspecified value`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.sliceConfig`

Each attribute in this set specifies an option in the `[Slice]` section of the unit. See [`systemd.slice(5)`](https://www.freedesktop.org/software/systemd/man/systemd.slice.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MemoryMax = "2G";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.startLimitBurst`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.startLimitIntervalSec`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.unitConfig`

Each attribute in this set specifies an option in the `[Unit]` section of the unit. See [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RequiresMountsFor = "/data";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.upheldBy`

Keep this unit running as long as the listed units are running. This is a continuously enforced version of wantedBy.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.upholds`

Keeps the specified running while this unit is running. A continuous version of `wants`.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.wantedBy`

Units that want (i.e. depend on) this unit. The default method for starting a unit by default at boot time is to set this option to `["multi-user.target"]` for system services. Likewise for user units (`systemd.user.<name>.*`) set it to `["default.target"]` to make a unit start by default when the user `<name>` logs on.

This option creates a `.wants` symlink in the given target that exists statelessly without the need for running `systemctl enable`. The `[Install]` section described in [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) however is not supported because it is a stateful process that does not fit well into the NixOS design.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.slices.<name>.wants`

Start the specified units when this unit is started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets`

Definition of systemd per-user target units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.enable`

If set to false, this unit will be a symlink to /dev/null. This is primarily useful to prevent specific template instances (e.g. `serial-getty@ttyS0`) from being started. Note that `enable=true` does not make a unit start by default at boot; if you want that, see `wantedBy`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.after`

If the specified units are started at the same time as this unit, delay this unit until they have started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.aliases`

Aliases of that unit.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.before`

If the specified units are started at the same time as this unit, delay them until this unit has started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.bindsTo`

Like ‘requires’, but in addition, if the specified units unexpectedly disappear, this unit will be stopped as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.conflicts`

If the specified units are started, then this unit is stopped and vice versa.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.description`

Description of this unit used in systemd messages and progress indicators.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.documentation`

A list of URIs referencing documentation for this unit or its configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.name`

The name of this systemd unit, including its extension. This can be used to refer to this unit from other systemd units.

**Type:** `string`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.onFailure`

A list of one or more units that are activated when this unit enters the "failed" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.onSuccess`

A list of one or more units that are activated when this unit enters the "inactive" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.overrideStrategy`

Defines how unit configuration is provided for systemd:

`asDropinIfExists` creates a unit file when no unit file is provided by the package otherwise it creates a drop-in file named `overrides.conf`.

`asDropin` creates a drop-in file named `overrides.conf`. Mainly needed to define instances for systemd template units (e.g. `systemd-nspawn@mycontainer.service`).

See also [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html).

**Type:** `one of "asDropinIfExists", "asDropin"`

**Default:**

```nix
"asDropinIfExists"
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.partOf`

If the specified units are stopped or restarted, then this unit is stopped or restarted as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.reloadTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be reloaded. If anything but a reload trigger changes in the unit file, the unit will be restarted instead.

**Type:** `list of (systemd option)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.requiredBy`

Units that require (i.e. depend on and need to go down with) this unit. As discussed in the `wantedBy` option description this also creates `.requires` symlinks automatically.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.requires`

Start the specified units when this unit is started, and stop this unit when the specified units are stopped or fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.requisite`

Similar to requires. However if the units listed are not started, they will not be started and the transaction will fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.restartTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be restarted.

**Type:** `list of unspecified value`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.startLimitBurst`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.startLimitIntervalSec`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.unitConfig`

Each attribute in this set specifies an option in the `[Unit]` section of the unit. See [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RequiresMountsFor = "/data";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.upheldBy`

Keep this unit running as long as the listed units are running. This is a continuously enforced version of wantedBy.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.upholds`

Keeps the specified running while this unit is running. A continuous version of `wants`.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.wantedBy`

Units that want (i.e. depend on) this unit. The default method for starting a unit by default at boot time is to set this option to `["multi-user.target"]` for system services. Likewise for user units (`systemd.user.<name>.*`) set it to `["default.target"]` to make a unit start by default when the user `<name>` logs on.

This option creates a `.wants` symlink in the given target that exists statelessly without the need for running `systemctl enable`. The `[Install]` section described in [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) however is not supported because it is a stateful process that does not fit well into the NixOS design.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.targets.<name>.wants`

Start the specified units when this unit is started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.tmpfiles.enable`

Whether to enable systemd user units systemd-tmpfiles-setup.service and systemd-tmpfiles-clean.timer.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.tmpfiles.rules`

Global user rules for creation, deletion and cleaning of volatile and temporary files automatically. See [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html) for the exact format.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "D %C - - - 7d"
]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.tmpfiles.users`

Per-user rules for creation, deletion and cleaning of volatile and temporary files automatically.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.tmpfiles.users.<name>.rules`

Per-user rules for creation, deletion and cleaning of volatile and temporary files automatically. See [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html) for the exact format.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "D %C - - - 7d"
]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units`

Definition of systemd per-user units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.enable`

If set to false, this unit will be a symlink to /dev/null. This is primarily useful to prevent specific template instances (e.g. `serial-getty@ttyS0`) from being started. Note that `enable=true` does not make a unit start by default at boot; if you want that, see `wantedBy`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.aliases`

Aliases of that unit.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.name`

The name of this systemd unit, including its extension. This can be used to refer to this unit from other systemd units.

**Type:** `string`

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.overrideStrategy`

Defines how unit configuration is provided for systemd:

`asDropinIfExists` creates a unit file when no unit file is provided by the package otherwise it creates a drop-in file named `overrides.conf`.

`asDropin` creates a drop-in file named `overrides.conf`. Mainly needed to define instances for systemd template units (e.g. `systemd-nspawn@mycontainer.service`).

See also [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html).

**Type:** `one of "asDropinIfExists", "asDropin"`

**Default:**

```nix
"asDropinIfExists"
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.requiredBy`

Units that require (i.e. depend on and need to go down with) this unit. As discussed in the `wantedBy` option description this also creates `.requires` symlinks automatically.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.text`

Text of this systemd unit.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.upheldBy`

Keep this unit running as long as the listed units are running. This is a continuously enforced version of wantedBy.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

## `systemd.user.units.<name>.wantedBy`

Units that want (i.e. depend on) this unit. The default method for starting a unit by default at boot time is to set this option to `["multi-user.target"]` for system services. Likewise for user units (`systemd.user.<name>.*`) set it to `["default.target"]` to make a unit start by default when the user `<name>` logs on.

This option creates a `.wants` symlink in the given target that exists statelessly without the need for running `systemctl enable`. The `[Install]` section described in [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) however is not supported because it is a stateful process that does not fit well into the NixOS design.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/user.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/user.nix)

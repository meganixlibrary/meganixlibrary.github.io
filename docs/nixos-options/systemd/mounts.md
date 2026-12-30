---
title: "systemd.mounts"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.mounts"
license: "MIT"
options: 31
---

# systemd.mounts

## `systemd.mounts`

Definition of systemd mount units; see [`systemd.mount(5)`](https://www.freedesktop.org/software/systemd/man/systemd.mount.html).

This is a list instead of an attrSet, because systemd mandates the names to be derived from the `where` attribute.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.enable`

If set to false, this unit will be a symlink to /dev/null. This is primarily useful to prevent specific template instances (e.g. `serial-getty@ttyS0`) from being started. Note that `enable=true` does not make a unit start by default at boot; if you want that, see `wantedBy`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.after`

If the specified units are started at the same time as this unit, delay this unit until they have started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.aliases`

Aliases of that unit.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.before`

If the specified units are started at the same time as this unit, delay them until this unit has started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.bindsTo`

Like ‘requires’, but in addition, if the specified units unexpectedly disappear, this unit will be stopped as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.conflicts`

If the specified units are started, then this unit is stopped and vice versa.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.description`

Description of this unit used in systemd messages and progress indicators.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.documentation`

A list of URIs referencing documentation for this unit or its configuration.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.mountConfig`

Each attribute in this set specifies an option in the `[Mount]` section of the unit. See [`systemd.mount(5)`](https://www.freedesktop.org/software/systemd/man/systemd.mount.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DirectoryMode = "0775";
}
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.name`

The name of this systemd unit, including its extension. This can be used to refer to this unit from other systemd units.

**Type:** `string`

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.onFailure`

A list of one or more units that are activated when this unit enters the "failed" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.onSuccess`

A list of one or more units that are activated when this unit enters the "inactive" state.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.options`

Options used to mount the file system.

**Type:** `strings concatenated with ","`

**Default:**

```nix
""
```

**Example:**

```nix
"noatime"
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.overrideStrategy`

Defines how unit configuration is provided for systemd:

`asDropinIfExists` creates a unit file when no unit file is provided by the package otherwise it creates a drop-in file named `overrides.conf`.

`asDropin` creates a drop-in file named `overrides.conf`. Mainly needed to define instances for systemd template units (e.g. `systemd-nspawn@mycontainer.service`).

See also [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html).

**Type:** `one of "asDropinIfExists", "asDropin"`

**Default:**

```nix
"asDropinIfExists"
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.partOf`

If the specified units are stopped or restarted, then this unit is stopped or restarted as well.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.reloadTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be reloaded. If anything but a reload trigger changes in the unit file, the unit will be restarted instead.

**Type:** `list of (systemd option)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.requiredBy`

Units that require (i.e. depend on and need to go down with) this unit. As discussed in the `wantedBy` option description this also creates `.requires` symlinks automatically.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.requires`

Start the specified units when this unit is started, and stop this unit when the specified units are stopped or fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.requisite`

Similar to requires. However if the units listed are not started, they will not be started and the transaction will fail.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.restartTriggers`

An arbitrary list of items such as derivations. If any item in the list changes between reconfigurations, the service will be restarted.

**Type:** `list of unspecified value`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.startLimitBurst`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.startLimitIntervalSec`

Configure unit start rate limiting. Units which are started more than startLimitBurst times within an interval time interval are not permitted to start any more.

**Type:** `signed integer`

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.type`

File system type.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"ext4"
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.unitConfig`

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

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.upheldBy`

Keep this unit running as long as the listed units are running. This is a continuously enforced version of wantedBy.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.upholds`

Keeps the specified running while this unit is running. A continuous version of `wants`.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.wantedBy`

Units that want (i.e. depend on) this unit. The default method for starting a unit by default at boot time is to set this option to `["multi-user.target"]` for system services. Likewise for user units (`systemd.user.<name>.*`) set it to `["default.target"]` to make a unit start by default when the user `<name>` logs on.

This option creates a `.wants` symlink in the given target that exists statelessly without the need for running `systemctl enable`. The `[Install]` section described in [`systemd.unit(5)`](https://www.freedesktop.org/software/systemd/man/systemd.unit.html) however is not supported because it is a stateful process that does not fit well into the NixOS design.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.wants`

Start the specified units when this unit is started.

**Type:** `list of string matching the pattern [a-zA-Z0-9@%:_.\\-]+[.](service|socket|device|mount|automount|swap|target|path|timer|scope|slice)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.what`

Absolute path of device node, file or other resource. (Mandatory)

**Type:** `string`

**Example:**

```nix
"/dev/sda1"
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

## `systemd.mounts.*.where`

Absolute path of a directory of the mount point. Will be created if it doesn't exist. (Mandatory)

**Type:** `string`

**Example:**

```nix
"/mnt"
```

**Declared in:** [nixos/modules/system/boot/systemd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd.nix)

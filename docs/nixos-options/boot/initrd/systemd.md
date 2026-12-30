---
title: "boot.initrd.systemd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.initrd.systemd"
license: "MIT"
options: 67
part_of: "boot/initrd.md"
---

# boot.initrd.systemd

## `boot.initrd.systemd.package`

The systemd package to use.

**Type:** `package`

**Default:**

```nix
config.systemd.package
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.packages`

Packages providing systemd units and hooks.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.systemd-cryptsetup-generator ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.additionalUpstreamUnits`

Additional units shipped with systemd that shall be enabled.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "debug-shell.service"
  "systemd-quotacheck.service"
]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.automounts`

Definition of systemd automount units. This is a list instead of an attrSet, because systemd mandates the names to be derived from the 'where' attribute.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.contents`

Set of files that have to be linked into the initrd

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "/etc/machine-id".source = /etc/machine-id;
}
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.contents.<name>.enable`

Whether to enable copying of this file and symlinking it.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.contents.<name>.dlopen.features`

Features to enable via dlopen ELF notes. These will be in addition to anything included via 'usePriority', regardless of their priority.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.contents.<name>.dlopen.usePriority`

Priority of dlopen ELF notes to include. "required" is minimal, "recommended" includes "required", and "suggested" includes "recommended".

See: <https://systemd.io/ELF_DLOPEN_METADATA/>

**Type:** `one of "required", "recommended", "suggested"`

**Default:**

```nix
"recommended"
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.contents.<name>.source`

Path of the source file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.contents.<name>.target`

Path of the symlink.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.contents.<name>.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.dbus.enable`

Whether to enable dbus in stage 1.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/dbus.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/dbus.nix)

## `boot.initrd.systemd.dmVerity.enable`

Mount verity-protected block devices in the initrd.

Enabling this option allows to use `systemd-veritysetup` and `systemd-veritysetup-generator` in the initrd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/dm-verity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/dm-verity.nix)

## `boot.initrd.systemd.emergencyAccess`

Set to true for unauthenticated emergency access, and false or null for no emergency access.

Can also be set to a hashed super user password to allow authenticated access to the emergency mode.

For emergency access after initrd, use `systemd.enableEmergencyMode` instead.

**Type:** `boolean or null or (string, not containing newlines or colons)`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.extraBin`

Tools to add to /bin

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  umount = "${pkgs.util-linux}/bin/umount";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.fido2.enable`

Whether to enable systemd FIDO2 support.

**Type:** `boolean`

**Default:**

```nix
config.boot.initrd.systemd.package.withFido2
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/fido2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/fido2.nix)

## `boot.initrd.systemd.groups`

Groups to include in initrd.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `boot.initrd.systemd.groups.<name>.gid`

ID of the group in initrd.

**Type:** `signed integer`

**Default:**

```nix
config.users.groups.${name}.gid
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `boot.initrd.systemd.initrdBin`

Packages to include in /bin for the stage 1 emergency shell.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.managerEnvironment`

Environment variables of PID 1. These variables are *not* passed to started units.

**Type:** `attribute set of (null or string or absolute path or package)`

**Default:**

```nix
''
  {
    PATH = "/bin:/sbin";
  }
''
```

**Example:**

```nix
{
  SYSTEMD_LOG_LEVEL = "debug";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.mounts`

Definition of systemd mount units. This is a list instead of an attrSet, because systemd mandates the names to be derived from the 'where' attribute.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.network.enable`

Whether to enable networkd or not.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.config`

Definition of global systemd network config.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.links`

Definition of systemd network links.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.netdevs`

Definition of systemd network devices.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.networks`

Definition of systemd networks.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.wait-online.enable`

Whether to enable the systemd-networkd-wait-online service.

systemd-networkd-wait-online can timeout and fail if there are no network interfaces available for it to manage. When systemd-networkd is enabled but a different service is responsible for managing the system's internet connection (for example, NetworkManager or connman are used to manage WiFi connections), this service is unnecessary and can be disabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.wait-online.anyInterface`

Whether to consider the network online when any interface is online, as opposed to all of them. This is useful on portable machines with a wired and a wireless interface, for example.

This is on by default if [`networking.useDHCP`](../../networking.md#networkingusedhcp) is enabled.

**Type:** `boolean`

**Default:**

```nix
"config.networking.useDHCP"
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.wait-online.extraArgs`

Extra command-line arguments to pass to systemd-networkd-wait-online. These also affect per-interface `systemd-network-wait-online@` services.

See `systemd-networkd-wait-online.service(8)` for all available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.wait-online.ignoredInterfaces`

Network interfaces to be ignored when deciding if the system is online.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "wg0"
]
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.network.wait-online.timeout`

Time to wait for the network to come online, in seconds. Set to 0 to disable.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
120
```

**Example:**

```nix
0
```

**Declared in:** [nixos/modules/system/boot/networkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/networkd.nix)

## `boot.initrd.systemd.paths`

Definition of systemd path units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.repart.enable`

Grow and add partitions to a partition table at boot time in the initrd. systemd-repart only works with GPT partition tables.

To run systemd-repart after the initrd, see `options.systemd.repart.enable`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/repart.nix)

## `boot.initrd.systemd.repart.device`

The device to operate on.

If `device == null`, systemd-repart will operate on the device backing the root partition. So in order to dynamically *create* the root partition in the initrd you need to set a device.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/dev/vda"
```

**Declared in:** [nixos/modules/system/boot/systemd/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/repart.nix)

## `boot.initrd.systemd.repart.discard`

Controls whether to issue the BLKDISCARD I/O control command on the space taken up by any added partitions or on the space in between them. Usually, it's a good idea to issue this request since it tells the underlying hardware that the covered blocks shall be considered empty, improving performance.

See [`systemd-repart(8)`](https://www.freedesktop.org/software/systemd/man/systemd-repart.html) for details.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/repart.nix)

## `boot.initrd.systemd.repart.empty`

Controls how to operate on empty devices that contain no partition table yet. See [`systemd-repart(8)`](https://www.freedesktop.org/software/systemd/man/systemd-repart.html) for details.

**Type:** `one of "refuse", "allow", "require", "force", "create"`

**Default:**

```nix
"refuse"
```

**Example:**

```nix
"require"
```

**Declared in:** [nixos/modules/system/boot/systemd/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/repart.nix)

## `boot.initrd.systemd.repart.extraArgs`

Extra command-line arguments to pass to systemd-repart.

See [`systemd-repart(8)`](https://www.freedesktop.org/software/systemd/man/systemd-repart.html) for all available options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/repart.nix)

## `boot.initrd.systemd.root`

Controls how systemd will interpret the root FS in initrd. See the description of the `root=` argument in [`kernel-command-line(7)`](https://www.freedesktop.org/software/systemd/man/kernel-command-line.html).

When set to "gpt-auto", [`systemd-gpt-auto-generator(8)`](https://www.freedesktop.org/software/systemd/man/systemd-gpt-auto-generator.html) automatically discovers and mounts the root, EFI System (ESP), swap, and various other partitions based on their partition type, allowing them to be effectively omitted from `fileSystems.<name>`. Note however that [`boot.initrd.supportedFilesystems`](../initrd.md#bootinitrdsupportedfilesystems) will not be inferred for partitions without an explicit [`fileSystems.<name>.fsType`](../../fileSystems.md#filesystemsnamefstype), therefore the filesystem names of all partitions mounted through "gpt-auto" must be manually appended to `supportedFilesystems`.

If root shall be omitted, set this option to `null`.

**Type:** `null or one of "fstab", "gpt-auto"`

**Default:**

```nix
"fstab"
```

**Example:**

```nix
"gpt-auto"
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.services`

Definition of systemd service units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.settings.Manager`

Options for the global systemd service manager used in initrd. See [`systemd-system.conf(5)`](https://www.freedesktop.org/software/systemd/man/systemd-system.conf.html) for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{
  DefaultEnvironment = "PATH=/bin:/sbin";
}
```

**Example:**

```nix
{
  KExecWatchdogSec = "5min";
  RebootWatchdogSec = "10min";
  RuntimeWatchdogSec = "30s";
  WatchdogDevice = "/dev/watchdog";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.slices`

Definition of slice configurations.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.sockets`

Definition of systemd socket units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.storePaths`

Store paths to copy into the initrd as well.

**Type:** `list of ((submodule) or ((optionally newline-terminated) single-line string or package) convertible to it)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.storePaths.*.enable`

Whether to enable copying of this file and symlinking it.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.storePaths.*.dlopen.features`

Features to enable via dlopen ELF notes. These will be in addition to anything included via 'usePriority', regardless of their priority.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.storePaths.*.dlopen.usePriority`

Priority of dlopen ELF notes to include. "required" is minimal, "recommended" includes "required", and "suggested" includes "recommended".

See: <https://systemd.io/ELF_DLOPEN_METADATA/>

**Type:** `one of "required", "recommended", "suggested"`

**Default:**

```nix
"recommended"
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.storePaths.*.source`

Path of the source file.

**Type:** `absolute path`

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.storePaths.*.target`

Path of the symlink.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.suppressedStorePaths`

Store paths specified in the storePaths option that should not be copied.

**Type:** `list of (optionally newline-terminated) single-line string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.suppressedUnits`

A list of units to skip when generating system systemd configuration directory. This has priority over upstream units, [`boot.initrd.systemd.units`](#bootinitrdsystemdunits), and [`boot.initrd.systemd.additionalUpstreamUnits`](#bootinitrdsystemdadditionalupstreamunits). The main purpose of this is to prevent a upstream systemd unit from being added to the initrd with any modifications made to it by other NixOS modules.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "systemd-backlight@.service"
]
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.targets`

Definition of systemd target units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.timers`

Definition of systemd timer units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.tmpfiles.settings`

Similar to [`systemd.tmpfiles.settings`](../../systemd/tmpfiles.md#systemdtmpfilessettings) but the rules are only applied by systemd-tmpfiles before `initrd-switch-root.target`.

See [`bootup(7)`](https://www.freedesktop.org/software/systemd/man/bootup.html).

**Type:** `attribute set of attribute set of attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "10-mypackage" = {
    "/var/lib/my-service/statefolder" = {
      d = {
        group = "root";
        mode = "0755";
        user = "root";
      };
    };
  };
}
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `boot.initrd.systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.age`

Delete a file when it reaches a certain age.

If a file or directory is older than the current time minus the age field, it is deleted.

If set to `"-"` no automatic clean-up is done.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"10d"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `boot.initrd.systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.argument`

An argument whose meaning depends on the type of operation.

Please see the upstream documentation for the meaning of this parameter in different situations: [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html)

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
""
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `boot.initrd.systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.group`

The group of the file.

This may either be a numeric ID or a user/group name.

If omitted or when set to `"-"`, the user and group of the user who invokes systemd-tmpfiles is used.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"root"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `boot.initrd.systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.mode`

The file access mode to use when creating this file or directory.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"0755"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `boot.initrd.systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.type`

The type of operation to perform on the file.

The type consists of a single letter and optionally one or more modifier characters.

Please see the upstream documentation for the available types and more details: [`tmpfiles.d(5)`](https://www.freedesktop.org/software/systemd/man/tmpfiles.d.html)

**Type:** `string`

**Default:**

```nix
"‹tmpfiles-type›"
```

**Example:**

```nix
"d"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `boot.initrd.systemd.tmpfiles.settings.<config-name>.<path>.<tmpfiles-type>.user`

The user of the file.

This may either be a numeric ID or a user/group name.

If omitted or when set to `"-"`, the user and group of the user who invokes systemd-tmpfiles is used.

**Type:** `string`

**Default:**

```nix
"-"
```

**Example:**

```nix
"root"
```

**Declared in:** [nixos/modules/system/boot/systemd/tmpfiles.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tmpfiles.nix)

## `boot.initrd.systemd.tpm2.enable`

Whether to enable systemd initrd TPM2 support.

**Type:** `boolean`

**Default:**

```nix
"boot.initrd.systemd.package.withTpm2Units"
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tpm2.nix)

## `boot.initrd.systemd.tpm2.pcrosseparator.enable`

Whether to enable systemd initrd boot phase OS userspace separator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tpm2.nix)

## `boot.initrd.systemd.tpm2.pcrphases.enable`

Whether to enable systemd initrd boot phase measurements.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/tpm2.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/tpm2.nix)

## `boot.initrd.systemd.units`

Definition of systemd units.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/initrd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/initrd.nix)

## `boot.initrd.systemd.users`

Users to include in initrd.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `boot.initrd.systemd.users.<name>.group`

Group the user belongs to in initrd.

**Type:** `(optionally newline-terminated) single-line string`

**Default:**

```nix
config.users.users.${name}.group
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `boot.initrd.systemd.users.<name>.shell`

The path to the user's shell in initrd.

**Type:** `absolute path, not containing newlines or colons`

**Default:**

```nix
${pkgs.shadow}/bin/nologin
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

## `boot.initrd.systemd.users.<name>.uid`

ID of the user in initrd.

**Type:** `signed integer`

**Default:**

```nix
config.users.users.${name}.uid
```

**Declared in:** [nixos/modules/config/users-groups.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/users-groups.nix)

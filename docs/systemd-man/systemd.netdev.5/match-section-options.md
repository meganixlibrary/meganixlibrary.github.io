---
title: "systemd.netdev(5): [Match] Section Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.netdev.html#%5BMatch%5D%20Section%20Options"
license: "LGPL-2.1-or-later"
summary: "Virtual Network Device configuration"
part_of: "systemd.netdev.5.md"
---

# systemd.netdev(5): [Match] Section Options

A virtual network device is only created if the [Match] section matches the current environment, or if the section is empty. The following keys are accepted:

## `Host=`

Matches against the hostname or machine ID of the host. See `ConditionHost=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `Virtualization=`

Checks whether the system is executed in a virtualized environment and optionally test whether it is a specific implementation. See `ConditionVirtualization=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `KernelCommandLine=`

Checks whether a specific kernel command line option is set. See `ConditionKernelCommandLine=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `KernelVersion=`

Checks whether the kernel version (as reported by `uname -r`) matches a certain expression. See `ConditionKernelVersion=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 237.

## `Version=`

Checks whether a software version matches a certain expression. See `ConditionVersion=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 258.

## `Credential=`

Checks whether the specified credential was passed to the `systemd-udevd.service` service. See [System and Service Credentials](https://systemd.io/CREDENTIALS) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 252.

## `Architecture=`

Checks whether the system is running on a specific architecture. See `ConditionArchitecture=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 211.

## `Firmware=`

Checks whether the system is running on a machine with the specified firmware. See `ConditionFirmware=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 249.

## `MachineTag=`

Matches against the tags assigned to the local machine. See `ConditionMachineTag=` in [systemd.unit(5)](../systemd.unit.5.md) for details. When prefixed with an exclamation mark (`!`), the result is negated. If an empty string is assigned, the previously assigned value is cleared.

Added in version 262.

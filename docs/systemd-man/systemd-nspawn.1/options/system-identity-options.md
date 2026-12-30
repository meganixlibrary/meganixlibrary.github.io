---
title: "systemd-nspawn(1): Options: System Identity Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#System%20Identity%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: System Identity Options

## `-M`, `--machine=`

Sets the machine name for this container. This name may be used to identify this container during its runtime (for example in tools like [machinectl(1)](../../machinectl.1.md) and similar), and is used to initialize the container's hostname (which the container can choose to override, however). If not specified, the last component of the root directory path of the container is used, possibly suffixed with a random identifier in case `--ephemeral` mode is selected. If the root directory selected is the host's root directory the host's hostname is used as default instead.

Added in version 202.

## `--hostname=`

Controls the hostname to set within the container, if different from the machine name. Expects a valid hostname as argument. If this option is used, the kernel hostname of the container will be set to this value, otherwise it will be initialized to the machine name as controlled by the `--machine=` option described above. The machine name is used for various aspect of identification of the container from the outside, the kernel hostname configurable with this option is useful for the container to identify itself from the inside. It is usually a good idea to keep both forms of identification synchronized, in order to avoid confusion. It is hence recommended to avoid usage of this option, and use `--machine=` exclusively. Note that regardless whether the container's hostname is initialized from the name set with `--hostname=` or the one set with `--machine=`, the container can later override its kernel hostname freely on its own as well.

Added in version 239.

## `--uuid=`

Set the specified UUID for the container. The init system will initialize `/etc/machine-id` from this if this file is not set yet. Note that this option takes effect only if `/etc/machine-id` in the container is unpopulated.

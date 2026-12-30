---
title: "systemd-nspawn(1): Options: Integration Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Integration%20Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Integration Options

## `--resolv-conf=`

Configures how `/etc/resolv.conf` inside of the container shall be handled (i.e. DNS configuration synchronization from host to container). Takes one of `off`, `copy-host`, `copy-static`, `copy-uplink`, `copy-stub`, `replace-host`, `replace-static`, `replace-uplink`, `replace-stub`, `bind-host`, `bind-static`, `bind-uplink`, `bind-stub`, `delete` or `auto`.

If set to `off` the `/etc/resolv.conf` file in the container is left as it is included in the image, and neither modified nor bind mounted over.

If set to `copy-host`, the `/etc/resolv.conf` file from the host is copied into the container, unless the file exists already and is not a regular file (e.g. a symlink). Similarly, if `replace-host` is used the file is copied, replacing any existing inode, including symlinks. Similarly, if `bind-host` is used, the file is bind mounted from the host into the container.

If set to `copy-static`, `replace-static` or `bind-static` the static `resolv.conf` file supplied with [systemd-resolved.service(8)](../../systemd-resolved.service.8.md) (specifically: `/usr/lib/systemd/resolv.conf`) is copied or bind mounted into the container.

If set to `copy-uplink`, `replace-uplink` or `bind-uplink` the uplink `resolv.conf` file managed by `systemd-resolved.service` (specifically: `/run/systemd/resolve/resolv.conf`) is copied or bind mounted into the container.

If set to `copy-stub`, `replace-stub` or `bind-stub` the stub `resolv.conf` file managed by `systemd-resolved.service` (specifically: `/run/systemd/resolve/stub-resolv.conf`) is copied or bind mounted into the container.

If set to `delete` the `/etc/resolv.conf` file in the container is deleted if it exists.

Finally, if set to `auto` the file is left as it is if private networking is turned on (see `--private-network`). Otherwise, if `systemd-resolved.service` is running its stub `resolv.conf` file is used, and if not the host's `/etc/resolv.conf` file. In the latter cases the file is copied if the image is writable, and bind mounted otherwise.

It's recommended to use `copy-…` or `replace-…` if the container shall be able to make changes to the DNS configuration on its own, deviating from the host's settings. Otherwise, `bind` is preferable, as it means direct changes to `/etc/resolv.conf` in the container are not allowed, as it is a read-only bind mount (but note that if the container has enough privileges, it might simply go ahead and unmount the bind mount anyway). Note that both if the file is bind mounted and if it is copied no further propagation of configuration is generally done after the one-time early initialization (this is because the file is usually updated through copying and renaming). Defaults to `auto`.

Added in version 239.

## `--timezone=`

Configures how `/etc/localtime` inside of the container (i.e. local timezone synchronization from host to container) shall be handled. Takes one of `off`, `copy`, `bind`, `symlink`, `delete` or `auto`. If set to `off` the `/etc/localtime` file in the container is left as it is included in the image, and neither modified nor bind mounted over. If set to `copy` the `/etc/localtime` file of the host is copied into the container. Similarly, if `bind` is used, the file is bind mounted from the host into the container. If set to `symlink`, a symlink is created pointing from `/etc/localtime` in the container to the timezone file in the container that matches the timezone setting on the host. If set to `delete`, the file in the container is deleted, should it exist. If set to `auto` and the `/etc/localtime` file of the host is a symlink, then `symlink` mode is used, and `copy` otherwise, except if the image is read-only in which case `bind` is used instead. Defaults to `auto`.

Added in version 239.

## `--link-journal=`

Control whether the container's journal shall be made visible to the host system. If enabled, allows viewing the container's journal files from the host (but not vice versa). Takes one of `no`, `host`, `try-host`, `guest`, `try-guest`, `auto`. If `no`, the journal is not linked. If `host`, the journal files are stored on the host file system (beneath `/var/log/journal/machine-id`) and the subdirectory is bind-mounted into the container at the same location. If `guest`, the journal files are stored on the guest file system (beneath `/var/log/journal/machine-id`) and the subdirectory is symlinked into the host at the same location. `try-host` and `try-guest` do the same but do not fail if the host does not have persistent journaling enabled, or if the container is in the `--ephemeral` mode. If `auto` (the default), and the right subdirectory of `/var/log/journal` exists, it will be bind mounted into the container. If the subdirectory does not exist, no linking is performed. Effectively, booting a container once with `guest` or `host` will link the journal persistently if further on the default of `auto` is used.

Note that `--link-journal=try-guest` is the default if the `systemd-nspawn@.service` template unit file is used.

Added in version 187.

## `-j`

Equivalent to `--link-journal=try-guest`.

Added in version 187.

## `--forward-journal=`

Forward the container's journal to the host by starting [systemd-journal-remote(8)](../../systemd-journal-remote.service.8.md) listening on a Unix socket that is bind-mounted into the container. The container's [systemd-journald(8)](../../systemd-journald.service.8.md) connects to the socket via the `journal.forward_to_socket` credential and streams journal entries to the host in real-time. Takes a path to a journal file or directory where the received entries will be stored. If the path ends in `.journal`, entries are written to a single file; otherwise, entries are split per host into the specified directory.

Added in version 261.

## `--forward-journal-max-use=BYTES`, `--forward-journal-keep-free=BYTES`, `--forward-journal-max-file-size=BYTES`, `--forward-journal-max-files=N`

These options configure the corresponding settings of [systemd-journal-remote(8)](../../systemd-journal-remote.service.8.md) when forwarding journal entries from the container. See [journal-remote.conf(5)](../../journal-remote.conf.5.md) for the descriptions of these settings.

Added in version 261.

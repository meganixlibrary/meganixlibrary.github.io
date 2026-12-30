---
title: "systemd.service(5): Options: LUOSession="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#LUOSession="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: LUOSession=

Takes a whitespace-separated list of names. For each name, when the service is started the service manager creates a LUO session via the [Live Update Orchestrator](https://docs.kernel.org/userspace-api/liveupdate.html) (LUO, i.e. `/dev/liveupdate`) and hands the resulting session file descriptor to the service through the file descriptor store, using the configured name as its `FDNAME=`. The session is hence passed to the service's processes via [sd_listen_fds(3)](../../sd_listen_fds.3.md), like any other file descriptor store entry. The service may then preserve additional file descriptors (such as [memfd_create(2)](https://man7.org/linux/man-pages/man2/memfd_create.2.html) memory file descriptors) in the session, which survive a `kexec`-based reboot and can be retrieved again on the other side.

A session is only handed out if one with the same name is not already present in the service's file descriptor store. This way a session handed out on first start, or restored across a `kexec`, is reused on the next start rather than replaced. The kernel-level session name is derived deterministically from the unit name and the configured name, so that it remains stable and unique, and it fits within the length limit imposed by the kernel.

This setting implies `FileDescriptorStoreMax=` is set to at least the number of configured sessions. To ensure the sessions are kept pinned and preserved across a `kexec`, combine this with `FileDescriptorStorePreserve=yes` (see above). If `/dev/liveupdate` is not available no session is handed out, and the service is started normally. This setting may be specified more than once, in which case the lists are combined. If the empty string is assigned the list is reset and all prior assignments have no effect.

For further information on the file descriptor store see the [File Descriptor Store](https://systemd.io/FILE_DESCRIPTOR_STORE) overview.

This option is only available for system services and is not supported for services running in per-user instances of the service manager.

Added in version 262.

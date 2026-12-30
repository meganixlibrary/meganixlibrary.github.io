---
title: "PulseAudio/Examples: PulseAudio from within a chroot"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio/Examples#PulseAudio_from_within_a_chroot"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 858325
updated: "2025-12-21"
part_of: "PulseAudio/Examples.md"
---

# PulseAudio/Examples: PulseAudio from within a chroot

PulseAudio clients, if not set up to connect to any specific server as described in [#PulseAudio over network](pulseaudio-over-network.md), will attempt to connect to the local PulseAudio server, failing which it will spawn a new server.

To allow for chrooted applications to access the PulseAudio server, you need to make the PulseAudio Unix socket available inside the chroot environment. By default, it is located at `$XDG_RUNTIME_DIR/pulse/native`, and since `$XDG_RUNTIME_DIR` is `/run/user/uid` by default, you can simply do `mount --rbind /run /chroot/run`.

`/dev/shm` should also be mounted for efficiency and good performance. Note that mounting `/home` would normally also allow sharing of the `~/.config/pulse` directory.

By default, PulseAudio selects the path to the Unix socket via `$XDG_RUNTIME_DIR`, so be sure to drag it along when you chroot as a normal user using [sudo](../../Sudo.md) (see [Sudo#Environment variables](../../Sudo.md#environment-variables)).

The UID inside the chroot must match the UID of the PulseAudio server for the Unix socket connection to work. Alternatively, you can reconfigure the PulseAudio server as described in [#Allowing multiple users to share a PulseAudio daemon](allowing-multiple-users-to-share-a-pulseaudio-daemon.md).

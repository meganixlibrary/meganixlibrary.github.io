---
title: "QEMU: Audio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Audio"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Audio

## Creating an audio backend

The `-audiodev` flag sets the audio backend driver on the host and its options.

To list availabe audio backend drivers:

```
$ qemu-system-x86_64 -audiodev help
```

Their optional settings are detailed in the [qemu(1)](https://man.archlinux.org/man/qemu.1) man page.

At the bare minimum, one need to choose an audio backend and set an id, for [PulseAudio](../PulseAudio.md) for example:

```
-audiodev pa,id=snd0
```

## Using the audio backend

### Intel HD Audio

For Intel HD Audio emulation, add both controller and codec devices. To list the available Intel HDA Audio devices:

```
$ qemu-system-x86_64 -device help | grep hda
```

Add the audio controller:

```
-device ich9-intel-hda
```

Also, add the audio codec and map it to a host audio backend id:

```
-device hda-output,audiodev=snd0
```

### Intel 82801AA AC97

For AC97 emulation just add the audio card device and map it to a host audio backend id:

```
-device AC97,audiodev=snd0
```

> **Note:**
> - If the audiodev backend is not provided, QEMU looks up for it and adds it automatically, this only works for a single audiodev. For example `-device intel-hda -device hda-duplex` will emulate `intel-hda` on the guest using the default audiodev backend.
> - Video graphics card emulated drivers for the guest machine may also cause a problem with the sound quality. Test one by one to make it work. You can list possible options with `qemu-system-x86_64 -h | grep vga`.

### VirtIO sound

VirtIO sound is also available since QEMU 8.2.0. The usage is:

```
-device virtio-sound-pci,audiodev=my_audiodev -audiodev alsa,id=my_audiodev
```

More information can be found in [QEMU documentation](https://www.qemu.org/docs/master/system/devices/virtio/virtio-snd.html).

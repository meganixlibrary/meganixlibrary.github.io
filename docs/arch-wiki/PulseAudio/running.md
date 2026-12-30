---
title: "PulseAudio: Running"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PulseAudio#Running"
license: "GFDL-1.3-or-later"
categories: ["Sound"]
revision: 861028
updated: "2026-01-13"
part_of: "PulseAudio.md"
---

# PulseAudio: Running

PulseAudio on Arch has `pulseaudio.socket` enabled by default for the [systemd/User](../Systemd/User.md) instance. This means that PulseAudio will automatically start when needed.

> **Note:**
> - To disable `pulseaudio.socket`, [mask](../Help/Reading.md#control-of-systemd-units) the `pulseaudio.socket` [user unit](../Systemd/User.md). This will allow you to have [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) installed without applications using it, e.g. you do not need sound or you are using an alternate sound server.
>   - This systemd-based approach takes precedence over the `autospawn` option described in [pulse-client.conf(5)](https://man.archlinux.org/man/pulse-client.conf.5). [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) comes with option disabled by default, so you need not worry about setting it yourself. [\[3\]](https://gitlab.archlinux.org/archlinux/packaging/packages/pulseaudio/-/blob/17.0+r43+g3e2bb8a1e-1/PKGBUILD?ref_type=tags#L173)
> - Many [desktop environments](../Desktop_environment.md) support [XDG Autostart](../XDG_Autostart.md). In those desktop environments, PulseAudio will be launched automatically regardless of the socket activation status.

For more information, see [PulseAudio: Running](https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/Running/).

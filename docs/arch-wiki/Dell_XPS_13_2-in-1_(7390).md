---
title: "Dell XPS 13 2-in-1 (7390)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_13_2-in-1_(7390)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 857823
updated: "2025-12-20"
---

# Dell XPS 13 2-in-1 (7390)

The New Dell XPS 13 2-in-1 (7390) is the model released in mid 2019 in most territories and is the second iteration of the Dell XPS 13 2-in-1 series, including an updated 10th generation Intel Ice Lake processor with Iris Plus integrated graphics. It can be used like a tablet when folding the display 180 degrees backwards and includes a enlarged 16:10 FHD+ or UHD touchscreen which should work out of the box. This includes support for Wacom pen technology (tested with the "Wacom Bamboo Ink Plus").

In order for Linux to see the internal NVMe SSD, it must be changed in the BIOS from the default "RAID mode" to "AHCI mode".

## Additional features

### Automatic screen rotation under GNOME and Wayland

Install the [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) package. The screen will now automatically rotate and keyboard input will be disabled in tablet mode. If the screen does not rotate automatically, try running

```
$ gsettings set org.gnome.settings-daemon.peripherals.touchscreen orientation-lock false
```

Alternatively, use `Super+o` to toggle lock state.

> **Note:** GNOME 40 has a regression in the [mutter](https://archlinux.org/packages/?name=mutter) package that prevents screen rotation from working. See <https://gitlab.gnome.org/GNOME/mutter/-/merge_requests/1846> for more information.

## Troubleshooting

### Fingerprint Reader

There are currently no drivers available for the fingerprint reader. More information:

[\[1\]](https://gitlab.freedesktop.org/libfprint/libfprint/issues?scope=all&utf8=%E2%9C%93&state=opened&search=goodix) libfprint issues adressing Goodix devices

[\[2\]](https://github.com/goodix) Older Goodix drivers

New work is being done on multiple Goodix fingerprint readers by reverse engineering the windows drivers:

[\[3\]](https://blog.th0m.as/misc/fingerprint-reversing/) Blog post about the actual progress

[\[4\]](https://discord.gg/WgQgQ4kV) Discord server where all device dumps are posted

### S3 Sleep

See [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

The screen will not be properly woken up on resume. To fix the screen wakeup issue, the following setting must be disabled in the BIOS settings: *POST Behaviour > Sign of Life > Early Dell Logo Display* [\[5\]](https://github.com/endeavour/DellXps7390-2in1-Manjaro-Linux-Fixes/issues/5)

### Sleep/Suspend causes slow system

Issue exists with aggressive suspend settings in clock modulation settings. Setting the MSR registers manually during system wakeup using systemd is a good solution.

Run command \`wrmsr -a 0x19a 0x0\` to set the registers to zero after suspend. Check the registers with \`rdmsr -a 0x19a \`

Reference [\[6\]](https://bbs.archlinux.org/viewtopic.php?id=199922)

### Thermal Throttling

By default, or [whatever was set on Windows](https://github.com/erpalma/throttled#a-word-about-manufacturer-provided-tooling) by Dell Power Manager, a very conservative power profile is set somewhere in memory (seems to persist BIOS resets) and starts throttling the CPU very early (2.4GHz out of 3.9GHz max on i7-1065G7).

This can be resolved using [throttled](https://archlinux.org/packages/?name=throttled). Despite originally conceived to resolve the same issue with Lenovo laptops, it works with Dell computers.

### Backlight

If you want to use xbacklight without [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel), you can install [acpilight](https://aur.archlinux.org/packages/acpilight/) (AUR). Make sure to add yourself to the `video` group.

For more info, see [Backlight](Backlight.md).

### Thunderbolt docks and external monitors

There is a known issue with the Dell Thunderbolt dock (WD19TB) that causes attached external monitors to lose the signal after anything between a few minutes and a few hours of use. A full power cycle resolves the issue temporarily. The fault is related to DisplayPort Multi-Stream-Transport (MST), which is used by the dock, and a faulty kernel implementation. The issue is being tracked here: [\[7\]](https://gitlab.freedesktop.org/drm/intel/-/issues/1453).

Disabling MST resolves the issue, but limits the dock to drive only 1 display across all its outputs. To disable MST, add the `i915.enable_dp_mst=0` [kernel parameter](Kernel_parameters.md).

You can drive an additional display by connecting a ThunderBolt3-to-DisplayPort cable to the ThunderBolt-connector on the back side of the dock, which is passed through to the device without MST for a total of 2 external screens.

### Hard crashes with IntelliJ IDEA

The Intel Ice Lake platform has a bug that causes the CPU to crash with certain compilation workloads of the IntelliJ IDEA IDE with old microcode versions.

The issue is resolved with the [microcode](Microcode.md) revision 0xa0 available with the [intel-ucode](https://archlinux.org/packages/?name=intel-ucode) package.

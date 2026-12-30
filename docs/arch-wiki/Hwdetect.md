---
title: "hwdetect"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Hwdetect"
license: "GFDL-1.3-or-later"
categories: ["Hardware detection and troubleshooting"]
revision: 884065
updated: "2026-08-30"
---

# hwdetect

**Related articles**

- [mkinitcpio](Mkinitcpio.md)

[hwdetect](https://gitlab.archlinux.org/archlinux/packaging/packages/hwdetect) is a hardware detection script primarily used to load or list modules for use in [mkinitcpio.conf](Mkinitcpio.md#configuration). As such, it informs its user about which kernel modules are required to drive the hardware. This is in contrast to many other tools, that only query the hardware, and show raw information, leaving the user with the task to associate that information with the required drivers. The script makes use of information exported by the [sysfs](https://en.wikipedia.org/wiki/Sysfs) subsystem employed by the Linux kernel.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [hwdetect](https://archlinux.org/packages/?name=hwdetect) package.

## Usage

See the hwdetect [source](https://gitlab.archlinux.org/archlinux/packaging/packages/hwdetect/-/blob/main/hwdetect?ref_type=heads), or run `hwdetect --help`.

### Examples

You can use the following method to populate `MODULES` in [mkinitcpio.conf](Mkinitcpio.md#configuration).

```
# hwdetect --show-modules
```

The command should have similar output to the following (system-dependant):

```
SOUND    : pcspkr
OTHER    : 8139cp 8139too ac
```

Depending on what is used, copy the module names to replace the `MODULES` section in `/etc/mkinitcpio.conf`. The system should now boot faster, as some, or all, of the hardware detection and modules dependencies calculations is already stated.

> **Note:**
> - The tool has dedicated output for usage within `/etc/mkinitcpio.conf`.
> - If any of the module names change because newer kernels have newer modules, or you install new hardware on your computer, you will need to generate the list of modules again and update `MODULES`.

## Tips and tricks

### Unused modules

To generate a list of modules currently not used, use the following script:

```
#!/bin/bash
modules=($(awk '{print $1}' /proc/modules))

for hw in $(hwdetect --show-modules | awk -F: '{gsub("-","_"); print $2}'); do
    if ! grep -q "$hw" <(printf '%s\n' "${modules[@]}"); then
        printf '%s\n' "$hw";
    fi
done
```

### Higher level modules

The converse script is also of interest as it lists modules which are higher level, in the sense that they are less related to specific pieces of hardware:

```
#!/bin/bash
lowlevel=($(hwdetect --show-modules | awk -F: '{gsub("-","_"); print $2}'))

for mod in $(awk '{print $1}' /proc/modules); do
    if ! grep -q "$mod" <(printf '%s\n' "${lowlevel[@]}"); then
        printf '%s\n' "$mod";
    fi
done
```

## See also

- [List of applications/Utilities#System information viewers](List_of_applications/Utilities/system.md#system-information-viewers)
- [lspci, lsusb, hwinfo, lshw](https://en.wikipedia.org/wiki/Lspci)

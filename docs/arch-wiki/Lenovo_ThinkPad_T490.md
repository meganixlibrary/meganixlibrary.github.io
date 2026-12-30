---
title: "Lenovo ThinkPad T490"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T490"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 889121
updated: "2026-10-29"
---

# Lenovo ThinkPad T490

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wireless |  | Yes |
| Audio |  | Yes |
| TrackPoint |  | Yes |
| Touchpad |  | Yes |
| Webcam | `04f2:b681` | Yes |
| Bluetooth |  | Yes |
| Mobile broadband | `2cb7:0210` | Yes |
| Fingerprint reader | `06cb:00bd` | Yes |
| MicroSD reader |  | Yes |

## Function keys

Most Function keys should work out of the box, but if it does not, bind mentioned keys to below commands:

- `F1` button: `amixer set Master toggle`.
- `F2` button: `amixer set Master 5%-`.
- `F3` button: `amixer set Master 5%+`.
- `F4` button: `amixer set Capture toggle`.

## Touchpad

Touchpad is problematic. By default, if you hold the thumb over the button area, the pointer will not move. Once the system is installed, the problem disappears when using KDE, while GNOME still exhibits the issue. In GNOME, use the following to fix the problem:

```
$ xinput set-prop 'SynPS/2 Synaptics TouchPad' 'libinput Click Method Enabled' 1 0
```

Even after doing this, the mouse pointer still jumps around when clicking the button sometimes.

> **This article or section is out of date.** **Reason:** This paragraph refers to systemd v245, we are on 251.3: is this still relevant? (Discuss in [Talk:Lenovo ThinkPad T490](https://wiki.archlinux.org/title/Talk:Lenovo_ThinkPad_T490))

[systemd](https://archlinux.org/packages/?name=systemd) v245 contains [broken hwdb entry](https://github.com/systemd/systemd/issues/15694) that sets invalid aspect ratio for the touchpad making it behave strangely.

## Mobile broadband

Fibocom L830-EB-00 LTE WWAN USB Modem works after following the instructions in [Mobile broadband modem](Mobile_broadband_modem.md).

## Fingerprint Sensor

The fingerprint sensor works with some recent firmware and software updates (2019-12-15). Driver development info: [\[1\]](https://gitlab.freedesktop.org/libfprint/libfprint/issues/181).

Use [fwupd](Fwupd.md) to install the latest firmware for "Synaptics Prometheus Fingerprint Reader". The update might have to be done manually as the released firmware is in testing; or you could [enable the testing remote in fwupd](https://github.com/fwupd/fwupd/wiki/LVFS-Testing-remote) to allow automated upgrade. The relevant firmwares are [Prometheus Fingerprint Reader](https://fwupd.org/lvfs/devices/com.synaptics.prometheus.firmware) and [Prometheus Fingerprint Reader Configuration](https://fwupd.org/lvfs/devices/com.synaptics.prometheus.config).

[fprint](Fprint.md) has more details on how to setup the fingerprint for [PAM](PAM.md) authentication for example.

## Known Issues

### Extremely high battery usage because of dedicated GPU

In short, because of a device-specific quirk in how Lenovo handles ACPI calls, you need the following [kernel command line](Kernel_parameters.md) parameter to successfully power off your dedicated GPU: `acpi_osi='!Linux-Lenovo-NV-HDMI-Audio'`.

If your laptop is equipped with a NVIDIA dedicated GPU (such as the GeForce MX250), you will likely encounter very high battery usage because the GPU will not turn off.

You can check the "power state" of the dedicated GPU with the following, where you need to change `3c:00.0` with the PCI Bus ID of your GPU you get from `lspci | grep -i nvidia`.

```
$ cat /sys/bus/pci/devices/0000:3c:00.0/power_state
```

or

```
$ cat /sys/bus/pci/devices/0000:3c:00.0/firmware_node/power_state
```

Power state 'D0' means your GPU is consuming a lot of power **right now**. Power states 'D3hot' and 'D3cold' are the low-power modes where the GPU is basically turned off, but still recognized by the kernel.

Use [bbswitch](https://aur.archlinux.org/packages/bbswitch/) (AUR) to disable the GPU altogether:

- [Install](Help/Reading.md#installation-of-packages) [NVIDIA](NVIDIA.md), [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) and [bbswitch](https://aur.archlinux.org/packages/bbswitch/) (AUR) (optionally, install [bumblebee](https://archlinux.org/packages/?name=bumblebee) or [nvidia-xrun](https://aur.archlinux.org/packages/nvidia-xrun/) (AUR) to enable the card on-demand).
- Make sure to have the following inside file `/etc/X11/nvidia-xorg.conf`, where the ID after "PCI:" (60 in the example above) will be the output you get from `lspci | grep -i nvidia`, converted from hex to decimal (e.g., from `3c` to `60`):
  ```
  Section "Device"
    Identifier "nvidia"
    Driver "nvidia"
    BusID "PCI:60:0:0"
  EndSection
  ```
- Load the bbswitch module at boot by running
  ```
  # echo bbswitch > /etc/modules-load.d/bbswitch.conf
  ```
- **Important**: Add `acpi_osi='!Linux-Lenovo-NV-HDMI-Audio'` to the [kernel command line](Kernel_parameters.md) parameters. [This article has a short explaination why](https://forums.lenovo.com/t5/ThinkPad-P-and-W-Series-Mobile/Disable-NVIDIA-P520-on-the-P43s-ACPI-Calls/m-p/4545175), and reboot. This step is required because of a Lenovo bug in how they handle ACPI calls, which bbswitch relies on to power on/off your GPU.
- You can now turn on/off the dedicated GPU by running the following
  ```
  # echo OFF > /proc/acpi/bbswitch
  # echo ON > /proc/acpi/bbswitch 
  ```

Check the power status of the GPU by running

```
$ cat /proc/acpi/bbswitch
```

> **Note:** *bbswitch* will not work if there is another driver using the GPU. If there is another driver using the GPU, you will get a warning inside [journal](Systemd/Journal.md). Simply remove as root the offending module with `rmmod nvidia` or `rmmod nouveau`.

If you want to boot with your GPU disabled, run:

```
# echo options bbswitch load_state=0 unload_state=1 > /etc/modprobe.d/bbswitch.conf
```

And blacklist any nvidia/nouveau driver that tries to load at boot, by editing `/etc/modprobe.d/blacklist.conf`:

```
blacklist nouveau
blacklist nvidia-drm
blacklist nvidia-modeset
blacklist nvidia-uvm
blacklist nvidia
```

If you did everything correctly, you should experience a significant drop in battery usage on idle (e.g., from 7W to 3.5W on idle), almost doubling your battery life.

### CPU throttling issue

With the BIOS Version 1.52 (this problem is known to occur on 1.52, it might still happen on other versions too), the CPU tends to throttle down to 400 MHz earlier than it should. In particular, this can be seen when using [Bumblebee](Bumblebee.md).

After installing BIOS Version 1.54, this problem is fixed.

### Speaker noise issue

The speaker on the Lenovo Thinkpad T490 may have a high static hissing noise, which does not change if you lower the volume, but stops if you mute the speaker or use the headphone jack. This problem cannot be fixed completely as of now. Updating to the most current BIOS version will make the speaker silent while it is not playing anything without you having to mute it all the time. But as soon as the user is playing sound, the noise will be back, clearly audible in the background.

Check the [Lenovo Support Website](https://support.lenovo.com/) for the newest BIOS Version.

### Slow wakeup after suspend

After suspend the laptop takes a few second until it becomes responsive. Disallowing the access to the [WWAN](ThinkPad_mobile_Internet.md) device in the BIOS solves this issue.

### 2101: Detection error on HDD0 (Main HDD)

If you get this error after a reboot using "LENSE30256GMSP34MEAT3TA" NVMe SSD, try adding `nvme_core.default_ps_max_latency_us=0` to your [kernel parameters](Kernel_parameters.md).

You can see some exceptions for some SSDs but not for this model since kernel v5.16 [core.c?h=v5.16#n2474](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/nvme/host/core.c?h=v5.16#n2474)

## ACPI

The default `/etc/acpi/handler.sh` script has a check for the device that looks like this:

```
ac_adapter)
        case "$2" in
            AC|ACAD|ADP0)
```

This will not work, since the T490 device is called `ACPI0003` which is not matched by the above check. The instructions in [acpid](Acpid.md) does mention a pattern that does work and it is recommended to use this instead.

## Also See

- [Lenovo Forums: A throttling fix is being investigated by Lenovo](https://web.archive.org/web/20191114160928/https://forums.lenovo.com/t5/Other-Linux-Discussions/X1C6-T480s-low-cTDP-and-trip-temperature-in-Linux/m-p/4535310/highlight/true#M13653).
- [Unix & Linux Stack Exchange: kernel - clarifying nvme apst problems for linux](https://unix.stackexchange.com/questions/612096/clarifying-nvme-apst-problems-for-linux)

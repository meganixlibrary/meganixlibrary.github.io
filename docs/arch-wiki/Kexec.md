---
title: "Kexec"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Kexec"
license: "GFDL-1.3-or-later"
categories: ["Boot process", "Kernel"]
revision: 888993
updated: "2026-10-28"
---

# Kexec

**Related articles**

- [systemd](Systemd.md)

[Kexec](https://en.wikipedia.org/wiki/Kexec) is a system call that enables you to load and boot into another kernel from the currently running kernel. This is useful for kernel developers or other people who need to reboot very quickly without waiting for the whole BIOS boot process to finish. Note that kexec may not work correctly for you due to devices *not* fully re-initializing when using this method, however this is rarely the case.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [kexec-tools](https://archlinux.org/packages/?name=kexec-tools) package.

## Rebooting using kexec

### Manually

You can manually invoke kexec using:

```
# kexec -l /boot/vmlinuz-linux --initrd=/boot/initramfs-linux.img --reuse-cmdline
# kexec -e
```

> **Warning:** Running `kexec -e` directly will not unmount active filesystems or terminate any running services gracefully.

It is also possible to load kernel manually and then let systemd handle service shutdown and kexec for you.

```
# kexec -l /boot/vmlinuz-linux --initrd=/boot/initramfs-linux.img --reuse-cmdline
# systemctl kexec
```

### systemd

By default, if [systemd-boot](Systemd-boot.md) is used and no kernel was loaded manually using `kexec -l` before, systemd will load the kernel specified in the default boot loader entry. For example, to reboot into the newer kernel after a system update, you may simply run:

```
# systemctl kexec
```

The command will refuse to execute if you have several `initrd` entries (e.g. for [Microcode](Microcode.md) updates) which are currently not supported.

#### Custom unit file

If the default behavior does not work for you or you desire to conveniently load custom kernels, you may wrap the kernel loading into a service unit. Create a new unit file, `kexec-load@.service`, that will load the specified kernel to be kexec'ed:

`/etc/systemd/system/kexec-load@.service`
```
[Unit]
Description=load %i kernel into the current kernel
Documentation=man:kexec(8)
DefaultDependencies=no
Before=shutdown.target umount.target final.target

[Service]
Type=oneshot
ExecStart=/usr/bin/kexec -l /boot/vmlinuz-%i --initrd=/boot/initramfs-%i.img --reuse-cmdline

[Install]
WantedBy=kexec.target
```

Then [enable](Help/Reading.md#control-of-systemd-units) the service file for the kernel you want to load, (e.g. for `linux` it will be `kexec-load@linux.service`)

Ensure that the shutdown hook is not part of your initramfs image by removing it from the `HOOKS` array in `/etc/mkinitcpio.conf`. If it is, remove it and [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

Then to kexec

```
# systemctl kexec
```

If you wish to load a different kernel for the next kexec, for example `linux-lts`, [disable](Help/Reading.md#control-of-systemd-units) the service for the current kernel and [enable](Help/Reading.md#control-of-systemd-units) the one for the new kernel.

#### Separate /boot partition

The above systemd unit file will fail if `/boot` is not on the root file system, as systemd will likely unmount `/boot` before it runs the kexec-load unit file. An alternative approach is to load a "hook" unit file that does nothing on startup and invokes kexec upon termination. By making this unit file conflict with `kexec.target` and only `kexec.target`, you can ensure the new kernel gets loaded early enough and only after a `systemctl kexec` command. Here is an alternate `/etc/systemd/system/kexec-load@.service` file that follows this strategy:

```
[Unit]
Description=hook to load vmlinuz-%i kernel upon kexec
Documentation=man:kexec(8)
DefaultDependencies=no
Requires=sysinit.target
After=sysinit.target

[Service]
Type=oneshot
ExecStart=-/usr/bin/true
RemainAfterExit=yes
ExecStop=/usr/bin/kexec -l /boot/vmlinuz-%i --initrd=/boot/initramfs-%i.img --reuse-cmdline

[Install]
WantedBy=basic.target
```

Note that `Conflicts=shutdown.target` is not really needed, as it is implicitly guaranteed by strict ordering on `sysinit.target` which itself `Conflicts=` with `shutdown.target`.

## Troubleshooting

### System hangs or reboots after "kexec_core: Starting new kernel"

The troubleshooting information on [General troubleshooting#Boot problems](General_troubleshooting.md#boot-problems) may be helpful for diagnosing the problem.

In some cases a hanging system might be an acpi related problem which can be checked on-the-fly like this:

```
# cmdline=$(cat /proc/cmdline)
# cmdline="$cmdline acpi_rsdp=$(grep -m1 ^ACPI /sys/firmware/efi/systab | cut -f2- -d=)"
# echo $cmdline
# ls -al /boot/
# kexec -l /boot/vmlinuz-linux-lts --initrd=/boot/initramfs-linux-lts.img --append="$cmdline"
# systemctl kexec
```

Please adapt the name of the initramfs image and the kernel according to your output of `ls -al /boot/`.

Adding the `acpi_rsdp` kernel parameter to the kexec command line has been suggested in [\[1\]](https://github.com/coreos/bugs/issues/167) and may solve the issue [in some cases](https://bbs.archlinux.org/viewtopic.php?id=219878) without the need to completely disable ACPI via `acpi=off`.

### No kernel mode-setting (Nvidia)

The graphics driver needs to be unloaded before a kexec, or the next kernel will not be able to gain exclusive control of the device. This is difficult to achieve manually because any programs which need exclusive control over the GPU (Xorg, display managers) must not be running. Below is an example [systemd service](Systemd.md#replacement-unit-files) that will unload the KMS driver right before kexec, which requires that you use `systemctl kexec`.

`/etc/systemd/system/unmodeset.service`
```
[Unit]
Description=Unload nvidia modesetting modules from kernel
Documentation=man:modprobe(8)
DefaultDependencies=no
After=umount.target
Before=kexec.target

[Service]
Type=oneshot
ExecStart=modprobe -r nvidia_drm

[Install]
WantedBy=kexec.target
```

Afterwards, [enable](Help/Reading.md#control-of-systemd-units) `unmodeset.service`

## See also

- [\[systemd-devel\] Right way to do kexec](https://lists.freedesktop.org/archives/systemd-devel/2012-March/004760.html)
- [kdump: a Kexec based crash dumping mechanism for Linux](https://docs.kernel.org/admin-guide/kdump/kdump.html)
- [Reboot Linux faster using kexec](https://web.archive.org/web/20090505132901/http://www.ibm.com/developerworks/linux/library/l-kexec.html)

---
title: "ASUS Eee PC T101MT"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_Eee_PC_T101MT"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 884396
updated: "2026-09-06"
---

# ASUS Eee PC T101MT

> **This article or section is out of date.** **Reason:** Last meaningful edit in 2013 (Discuss in [Talk:ASUS Eee PC T101MT](https://wiki.archlinux.org/title/Talk:ASUS_Eee_PC_T101MT))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| Keyboard |  | Yes |
| Video |  | Yes |
| Webcam |  | Yes |
| Ethernet |  | Yes |
| Card Reader |  | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |

## Function keys

Suspend-, Brightness- and Audiokeys work. Others may need special configuration.

Suspendkey was executing the suspend from KDE and from the acpi Interface. Disabling the KDE event made the Suspend work.

## Power management

### Suspend

Touchscreen is not working afterwards.

It will work after you reload hid_multitouch kernel module:

```
# rmmod hid_multitouch
# modprobe hid_multitouch
```

As a workaround, you can add the following line to the file '/etc/pm/config.d/modules':

```
SUSPEND_MODULES="hid_multitouch"
```

This way the kernel module will be explicitly unloaded before suspend.

If you are using twofing you also need to restart it:

```
$ killall twofing
$ twofing --wait
```

[This instruction may be useful for solving this problem](https://www.pc-freak.net/blog/setting-script-to-be-executed-before-and-after-suspend-and-resume-in-hibernate-on-debian-squeeze/)

### Hibernate

Not Working.

## Brightness

With some Eee PC's, the brightness setting are either too low, or are sometimes a little inconsistent or arbitrary (cycling high/low/completely off). If you have issues with this, issue this command to fix it and optionally regenerate your [boot loader](Arch_boot_process.md#boot-loader) configuration:

```
# setpci -s 00:02.0 f4.b=80
```

The 80 represents the highest brightness level in hexadecimal, which can be replaced with up to FF if desired. 80 is about half, being approximately the same brightness range as Windows or GRUB.

This is not permanent, so it must be [autostarted](Autostarting.md) at boot.

## See also

- <https://www.asus.com/Laptops/Eee_PC_T101MT>

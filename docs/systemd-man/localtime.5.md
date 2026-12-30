---
title: "localtime(5)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/localtime.html"
license: "LGPL-2.1-or-later"
summary: "Local timezone configuration file"
---

# localtime(5)

localtime — Local timezone configuration file

`/etc/localtime` -> `../usr/share/zoneinfo/…`

## Description

The `/etc/localtime` file configures the system-wide timezone of the local system that is used by applications for presentation to the user. It should be an absolute or relative symbolic link pointing to `/usr/share/zoneinfo/`, followed by a timezone identifier such as `Europe/Berlin` or `Etc/UTC`. The resulting link should lead to the corresponding binary [tzfile(5)](https://man7.org/linux/man-pages/man5/tzfile.5.html) timezone data for the configured timezone.

Because the timezone identifier is extracted from the symlink target name of `/etc/localtime`, this file may not be a normal file or hardlink.

If `/etc/localtime` is missing, the default `UTC` timezone is used.

The timezone may be overridden for individual programs by using the `$TZ` environment variable. See [environ(7)](https://man7.org/linux/man-pages/man7/environ.7.html).

You may use [timedatectl(1)](timedatectl.1.md) to change the settings of this file from the command line during runtime. Use [systemd-firstboot(1)](systemd-firstboot.1.md) to initialize the time zone on mounted (but not booted) system images.

## See Also

[systemd(1)](systemd.1.md), [tzset(3)](https://man7.org/linux/man-pages/man3/tzset.3.html), localtime(3), [timedatectl(1)](timedatectl.1.md), [systemd-timedated.service(8)](systemd-timedated.service.8.md), [systemd-firstboot(1)](systemd-firstboot.1.md)

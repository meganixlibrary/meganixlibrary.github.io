---
title: "systemd-nspawn(1): Options: Credentials"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Credentials"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: Credentials

## `--load-credential=ID:PATH`, `--set-credential=ID:VALUE`

Pass a credential to the container. These two options correspond to the `LoadCredential=` and `SetCredential=` settings in unit files. See [systemd.exec(5)](../../systemd.exec.5.md) for details about these concepts, as well as the syntax of the option's arguments.

Note: when `systemd-nspawn` runs as systemd system service it can propagate the credentials it received via `LoadCredential=`/`SetCredential=` to the container payload. A systemd service manager running as PID 1 in the container can further propagate them to the services it itself starts. It is thus possible to easily propagate credentials from a parent service manager to a container manager service and from there into its payload. This can even be done recursively.

In order to embed binary data into the credential data for `--set-credential=`, use C-style escaping (i.e. `\n` to embed a newline, or `\x00` to embed a `NUL` byte). Note that the invoking shell might already apply unescaping once, hence this might require double escaping!

The [systemd-sysusers.service(8)](../../systemd-sysusers.8.md) and [systemd-firstboot(1)](../../systemd-firstboot.1.md) services read credentials configured this way for the purpose of configuring the container's root user's password and shell, as well as system locale, keymap and timezone during the first boot process of the container. This is particularly useful in combination with `--volatile=yes` where every single boot appears as first boot, since configuration applied to `/etc/` is lost on container reboot cycles. See the respective man pages for details. Example:

```
# systemd-nspawn -i image.raw \
          --volatile=yes \
          --set-credential=firstboot.locale:de_DE.UTF-8 \
          --set-credential=passwd.hashed-password.root:'$y$j9T$yAuRJu1o5HioZAGDYPU5d.$F64ni6J2y2nNQve90M/p0ZP0ECP/qqzipNyaY9fjGpC' \
          -b
```

The above command line will invoke the specified image file `image.raw` in volatile mode, i.e. with empty `/etc/` and `/var/`. The container payload will recognize this as a first boot, and will invoke `systemd-firstboot.service`, which then reads the two passed credentials to configure the system's initial locale and root password.

Added in version 247.

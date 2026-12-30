---
title: "homectl(1): CIFS User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#CIFS%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): CIFS User Record Properties

## `--cifs-domain=DOMAIN`, `--cifs-user-name=USER`, `--cifs-service=SERVICE`, `--cifs-extra-mount-options=OPTIONS`

Configures the Windows File Sharing (CIFS) domain and user to associate with the home directory/user account, as well as the file share ("service") to mount as directory. The latter is used when `cifs` storage is selected. The file share should be specified in format `//host/share/directory/…`. The directory part is optional — if not specified, the home directory will be placed in the top-level directory of the share. The `--cifs-extra-mount-options=` setting allows specifying additional mount options when mounting the share, see [mount.cifs(8)](https://man7.org/linux/man-pages/man8/mount.cifs.8.html) for details.

Added in version 245.

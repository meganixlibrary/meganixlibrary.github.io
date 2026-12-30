---
title: "systemd-nspawn(1): Options: --settings=MODE"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#--settings=MODE"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1/options.md"
---

# systemd-nspawn(1): Options: --settings=MODE

Controls whether `systemd-nspawn` shall search for and use additional per-container settings from `.nspawn` files. Takes a boolean or the special values `override` or `trusted`.

If enabled (the default), a settings file named after the machine (as specified with the `--machine=` setting, or derived from the directory or image file name) with the suffix `.nspawn` is searched in `/etc/systemd/nspawn/` and `/run/systemd/nspawn/`. If it is found there, its settings are read and used. If it is not found there, it is subsequently searched in the same directory as the image file or in the immediate parent of the root directory of the container. In this case, if the file is found, its settings will be also read and used, but potentially unsafe settings are ignored. Note that in both these cases, settings on the command line take precedence over the corresponding settings from loaded `.nspawn` files, if both are specified. Unsafe settings are considered all settings that elevate the container's privileges or grant access to additional resources such as files or directories of the host. For details about the format and contents of `.nspawn` files, consult [systemd.nspawn(5)](../../systemd.nspawn.5.md).

If this option is set to `override`, the file is searched, read and used the same way, however, the order of precedence is reversed: settings read from the `.nspawn` file will take precedence over the corresponding command line options, if both are specified.

If this option is set to `trusted`, the file is searched, read and used the same way, but regardless of being found in `/etc/systemd/nspawn/`, `/run/systemd/nspawn/` or next to the image file or container root directory, all settings will take effect, however, command line arguments still take precedence over corresponding settings.

If disabled, no `.nspawn` file is read and no settings except the ones on the command line are in effect.

Added in version 226.

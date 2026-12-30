---
title: "homectl(1): Credentials"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Credentials"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Credentials

When invoked with the `firstboot` command, `homectl` supports the service credentials logic as implemented by `ImportCredential=`/`LoadCredential=`/`SetCredential=` (see [systemd.exec(5)](../systemd.exec.5.md) for details). The following credentials are used when passed in:

## `home.create.*`

If one or more credentials whose names begin with `home.create.`, followed by a valid UNIX username are passed, a new home area is created, one for each specified user record.

Added in version 256.

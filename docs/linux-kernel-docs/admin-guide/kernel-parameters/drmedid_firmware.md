---
title: "The kernel's command-line parameters: drm.edid_firmware="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=drm.edid_firmware%3D%5B%3Cconnector%3E%3A%5D%3Cfile%3E%5B%2C%5B%3Cconnector%3E%3A%5D%3Cfile%3E%5D,-Broken"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: drm.edid_firmware=

```
drm.edid_firmware=[<connector>:]<file>[,[<connector>:]<file>]
                Broken monitors, graphic adapters, KVMs and EDIDless
                panels may send no or incorrect EDID data sets.
                This parameter allows to specify an EDID data sets
                in the /lib/firmware directory that are used instead.
                An EDID data set will only be used for a particular
                connector, if its name and a colon are prepended to
                the EDID name. Each connector may use a unique EDID
                data set by separating the files with a comma. An EDID
                data set with no connector name will be used for
                any connectors not explicitly specified.
```

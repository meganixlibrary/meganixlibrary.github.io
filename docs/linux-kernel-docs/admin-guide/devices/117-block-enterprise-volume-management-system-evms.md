---
title: "Linux allocated devices (4.x+ version): 117 block: Enterprise Volume Management System (EVMS)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=117%20block,-Enterprise"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 117 block: Enterprise Volume Management System (EVMS)

```
117 block       Enterprise Volume Management System (EVMS)

               The EVMS driver uses a layered, plug-in model to provide
               unparalleled flexibility and extensibility in managing
               storage.  This allows for easy expansion or customization
               of various levels of volume management.  Requested by
               Mark Peloquin (peloquin at us.ibm.com).

               Note: EVMS populates and manages all the devnodes in
               /dev/evms.

               http://sf.net/projects/evms

                  0 = /dev/evms/block_device   EVMS block device
                  1 = /dev/evms/legacyname1    First EVMS legacy device
                  2 = /dev/evms/legacyname2    Second EVMS legacy device
                   ...
                   Both ranges can grow (down or up) until they meet.
                   ...
                254 = /dev/evms/EVMSname2      Second EVMS native device
                255 = /dev/evms/EVMSname1      First EVMS native device

               Note: legacyname(s) are derived from the normal legacy
               device names.  For example, /dev/hda5 would become
               /dev/evms/hda5.
```

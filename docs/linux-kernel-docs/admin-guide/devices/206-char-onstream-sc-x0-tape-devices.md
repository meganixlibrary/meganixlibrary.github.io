---
title: "Linux allocated devices (4.x+ version): 206 char: OnStream SC-x0 tape devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=206%20char,-OnStream"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 206 char: OnStream SC-x0 tape devices

```
206 char       OnStream SC-x0 tape devices
                 0 = /dev/osst0                First OnStream SCSI tape, mode 0
                 1 = /dev/osst1                Second OnStream SCSI tape, mode 0
                   ...
                32 = /dev/osst0l               First OnStream SCSI tape, mode 1
                33 = /dev/osst1l               Second OnStream SCSI tape, mode 1
                   ...
                64 = /dev/osst0m               First OnStream SCSI tape, mode 2
                65 = /dev/osst1m               Second OnStream SCSI tape, mode 2
                   ...
                96 = /dev/osst0a               First OnStream SCSI tape, mode 3
                97 = /dev/osst1a               Second OnStream SCSI tape, mode 3
                   ...
               128 = /dev/nosst0               No rewind version of /dev/osst0
               129 = /dev/nosst1               No rewind version of /dev/osst1
                   ...
               160 = /dev/nosst0l              No rewind version of /dev/osst0l
               161 = /dev/nosst1l              No rewind version of /dev/osst1l
                   ...
               192 = /dev/nosst0m              No rewind version of /dev/osst0m
               193 = /dev/nosst1m              No rewind version of /dev/osst1m
                   ...
               224 = /dev/nosst0a              No rewind version of /dev/osst0a
               225 = /dev/nosst1a              No rewind version of /dev/osst1a
                   ...

               The OnStream SC-x0 SCSI tapes do not support the
               standard SCSI SASD command set and therefore need
               their own driver "osst". Note that the IDE, USB (and
               maybe ParPort) versions may be driven via ide-scsi or
               usb-storage SCSI emulation and this osst device and
               driver as well.  The ADR-x0 drives are QIC-157
               compliant and don't need osst.
```

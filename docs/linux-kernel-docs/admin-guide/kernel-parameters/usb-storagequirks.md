---
title: "The kernel's command-line parameters: usb-storage.quirks="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=usb%2Dstorage.quirks%3D,-%5BUMS%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: usb-storage.quirks=

```
usb-storage.quirks=
                [UMS] A list of quirks entries to supplement or
                override the built-in unusual_devs list.  List
                entries are separated by commas.  Each entry has
                the form VID:PID:Flags where VID and PID are Vendor
                and Product ID values (4-digit hex numbers) and
                Flags is a set of characters, each corresponding
                to a common usb-storage quirk flag as follows:
                        a = SANE_SENSE (collect more than 18 bytes
                                of sense data, not on uas);
                        b = BAD_SENSE (don't collect more than 18
                                bytes of sense data, not on uas);
                        c = FIX_CAPACITY (decrease the reported
                                device capacity by one sector);
                        d = NO_READ_DISC_INFO (don't use
                                READ_DISC_INFO command, not on uas);
                        e = NO_READ_CAPACITY_16 (don't use
                                READ_CAPACITY_16 command);
                        f = NO_REPORT_OPCODES (don't use report opcodes
                                command, uas only);
                        g = MAX_SECTORS_240 (don't transfer more than
                                240 sectors at a time, uas only);
                        h = CAPACITY_HEURISTICS (decrease the
                                reported device capacity by one
                                sector if the number is odd);
                        i = IGNORE_DEVICE (don't bind to this
                                device);
                        j = NO_REPORT_LUNS (don't use report luns
                                command, uas only);
                        k = NO_SAME (do not use WRITE_SAME, uas only)
                        l = NOT_LOCKABLE (don't try to lock and
                                unlock ejectable media, not on uas);
                        m = MAX_SECTORS_64 (don't transfer more
                                than 64 sectors = 32 KB at a time,
                                not on uas);
                        n = INITIAL_READ10 (force a retry of the
                                initial READ(10) command, not on uas);
                        o = CAPACITY_OK (accept the capacity
                                reported by the device, not on uas);
                        p = WRITE_CACHE (the device cache is ON
                                by default, not on uas);
                        r = IGNORE_RESIDUE (the device reports
                                bogus residue values, not on uas);
                        s = SINGLE_LUN (the device has only one
                                Logical Unit);
                        t = NO_ATA_1X (don't allow ATA(12) and ATA(16)
                                commands, uas only);
                        u = IGNORE_UAS (don't bind to the uas driver);
                        w = NO_WP_DETECT (don't test whether the
                                medium is write-protected).
                        y = ALWAYS_SYNC (issue a SYNCHRONIZE_CACHE
                                even if the device claims no cache,
                                not on uas)
                Example: quirks=0419:aaf5:rl,0421:0433:rc
```

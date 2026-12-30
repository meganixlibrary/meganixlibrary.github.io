---
title: "systemd-boot-clear-sysfail.service(8)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-boot-clear-sysfail.service.html"
license: "LGPL-2.1-or-later"
summary: "Clear LoaderEntrySysFail entry"
---

# systemd-boot-clear-sysfail.service(8)

systemd-boot-clear-sysfail.service — Clear LoaderEntrySysFail entry

`systemd-boot-clear-sysfail.service`

## Description

`systemd-boot-clear-sysfail.service` is a system service that automatically clears the 'LoaderEntrySysFail' boot loader entry if the boot was successful and the 'LoaderSysFailReason' EFI variable, which indicates the reason for the system failure, is not set.

The `systemd-boot-clear-sysfail.service` unit invokes the `bootctl --graceful set-sysfail ""` command, which clears the LoaderEntrySysFail entry. The service is conditionalized so that it is run only when a LoaderSysFailReason entry is not set.

For further details see [bootctl(1)](bootctl.1.md), regarding the command this service invokes.

## See Also

[systemd(1)](systemd.1.md), [bootctl(1)](bootctl.1.md), [systemd-boot(7)](systemd-boot.7.md)

---
title: "systemd.service(5): Options: USBFunctionDescriptors="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#USBFunctionDescriptors="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: USBFunctionDescriptors=

Configure the location of a file containing [USB FunctionFS](https://docs.kernel.org/usb/functionfs.html) descriptors, for implementation of USB gadget functions. This is used only in conjunction with a socket unit with `ListenUSBFunction=` configured. The contents of this file are written to the `ep0` file after it is opened.

Added in version 227.

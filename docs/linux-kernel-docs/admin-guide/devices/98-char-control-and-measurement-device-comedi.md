---
title: "Linux allocated devices (4.x+ version): 98 char: Control and Measurement Device (comedi)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=98%20char,-Control"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 98 char: Control and Measurement Device (comedi)

```
98 char       Control and Measurement Device (comedi)
                0 = /dev/comedi0      First comedi device
                1 = /dev/comedi1      Second comedi device
                  ...
               47 = /dev/comedi47     48th comedi device

              Minors 48 to 255 are reserved for comedi subdevices with
              pathnames of the form "/dev/comediX_subdY", where "X" is the
              minor number of the associated comedi device and "Y" is the
              subdevice number.  These subdevice minors are assigned
              dynamically, so there is no fixed mapping from subdevice
              pathnames to minor numbers.

              See https://www.comedi.org/ for information about the Comedi
              project.
```

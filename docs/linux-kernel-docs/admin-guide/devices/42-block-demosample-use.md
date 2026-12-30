---
title: "Linux allocated devices (4.x+ version): 42 block: Demo/sample use"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=42%20block,-Demo%2Fsample"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 42 block: Demo/sample use

```
42 block      Demo/sample use

              This number is intended for use in sample code, as
              well as a general "example" device number.  It
              should never be used for a device driver that is being
              distributed; either obtain an official number or use
              the local/experimental range.  The sudden addition or
              removal of a driver with this number should not cause
              ill effects to the system (bugs excepted.)

              IN PARTICULAR, ANY DISTRIBUTION WHICH CONTAINS A
              DEVICE DRIVER USING MAJOR NUMBER 42 IS NONCOMPLIANT.
```

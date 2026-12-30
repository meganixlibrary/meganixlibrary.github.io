---
title: "Linux allocated devices (4.x+ version): 232 char: Biometric Devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=232%20char,-Biometric"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 232 char: Biometric Devices

```
232 char       Biometric Devices
               0 = /dev/biometric/sensor0/fingerprint  first fingerprint sensor on first device
               1 = /dev/biometric/sensor0/iris         first iris sensor on first device
               2 = /dev/biometric/sensor0/retina       first retina sensor on first device
               3 = /dev/biometric/sensor0/voiceprint   first voiceprint sensor on first device
               4 = /dev/biometric/sensor0/facial       first facial sensor on first device
               5 = /dev/biometric/sensor0/hand         first hand sensor on first device
                 ...
               10 = /dev/biometric/sensor1/fingerprint first fingerprint sensor on second device
                 ...
               20 = /dev/biometric/sensor2/fingerprint first fingerprint sensor on third device
                 ...
```

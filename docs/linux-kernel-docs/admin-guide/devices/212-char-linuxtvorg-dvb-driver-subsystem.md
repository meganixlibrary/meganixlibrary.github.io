---
title: "Linux allocated devices (4.x+ version): 212 char: LinuxTV.org DVB driver subsystem"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=212%20char,-LinuxTV.org"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 212 char: LinuxTV.org DVB driver subsystem

```
212 char       LinuxTV.org DVB driver subsystem
                 0 = /dev/dvb/adapter0/video0    first video decoder of first card
                 1 = /dev/dvb/adapter0/audio0    first audio decoder of first card
                 2 = /dev/dvb/adapter0/sec0      (obsolete/unused)
                 3 = /dev/dvb/adapter0/frontend0 first frontend device of first card
                 4 = /dev/dvb/adapter0/demux0    first demux device of first card
                 5 = /dev/dvb/adapter0/dvr0      first digital video recoder device of first card
                 6 = /dev/dvb/adapter0/ca0       first common access port of first card
                 7 = /dev/dvb/adapter0/net0      first network device of first card
                 8 = /dev/dvb/adapter0/osd0      first on-screen-display device of first card
                 9 = /dev/dvb/adapter0/video1    second video decoder of first card
                   ...
                64 = /dev/dvb/adapter1/video0    first video decoder of second card
                   ...
               128 = /dev/dvb/adapter2/video0    first video decoder of third card
                   ...
               196 = /dev/dvb/adapter3/video0    first video decoder of fourth card
```

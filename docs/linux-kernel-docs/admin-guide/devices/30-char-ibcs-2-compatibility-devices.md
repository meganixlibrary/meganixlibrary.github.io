---
title: "Linux allocated devices (4.x+ version): 30 char: iBCS-2 compatibility devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=30%20char,-iBCS%2D2"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 30 char: iBCS-2 compatibility devices

```
30 char       iBCS-2 compatibility devices
                0 = /dev/socksys      Socket access
                1 = /dev/spx          SVR3 local X interface
               32 = /dev/inet/ip      Network access
               33 = /dev/inet/icmp
               34 = /dev/inet/ggp
               35 = /dev/inet/ipip
               36 = /dev/inet/tcp
               37 = /dev/inet/egp
               38 = /dev/inet/pup
               39 = /dev/inet/udp
               40 = /dev/inet/idp
               41 = /dev/inet/rawip

              Additionally, iBCS-2 requires the following links:

              /dev/ip -> /dev/inet/ip
              /dev/icmp -> /dev/inet/icmp
              /dev/ggp -> /dev/inet/ggp
              /dev/ipip -> /dev/inet/ipip
              /dev/tcp -> /dev/inet/tcp
              /dev/egp -> /dev/inet/egp
              /dev/pup -> /dev/inet/pup
              /dev/udp -> /dev/inet/udp
              /dev/idp -> /dev/inet/idp
              /dev/rawip -> /dev/inet/rawip
              /dev/inet/arp -> /dev/inet/udp
              /dev/inet/rip -> /dev/inet/udp
              /dev/nfsd -> /dev/socksys
              /dev/X0R -> /dev/null (? apparently not required ?)
```

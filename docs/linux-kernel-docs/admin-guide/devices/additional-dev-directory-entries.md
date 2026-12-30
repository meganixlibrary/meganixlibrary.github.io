---
title: "Linux allocated devices (4.x+ version): Additional /dev/ directory entries"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#additional-dev-directory-entries"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): Additional /dev/ directory entries

This section details additional entries that should or may exist in the /dev directory. It is preferred that symbolic links use the same form (absolute or relative) as is indicated here. Links are classified as "hard" or "symbolic" depending on the preferred type of link; if possible, the indicated type of link should be used.

## Compulsory links

These links should exist on all systems:

|             |               |          |                        |
|-------------|---------------|----------|------------------------|
| /dev/fd     | /proc/self/fd | symbolic | File descriptors       |
| /dev/stdin  | fd/0          | symbolic | stdin file descriptor  |
| /dev/stdout | fd/1          | symbolic | stdout file descriptor |
| /dev/stderr | fd/2          | symbolic | stderr file descriptor |
| /dev/nfsd   | socksys       | symbolic | Required by iBCS-2     |
| /dev/X0R    | null          | symbolic | Required by iBCS-2     |

Note: `/dev/X0R` is \<letter X>-\<digit 0>-\<letter R>.

## Recommended links

It is recommended that these links exist on all systems:

|              |             |          |                            |
|--------------|-------------|----------|----------------------------|
| /dev/core    | /proc/kcore | symbolic | Backward compatibility     |
| /dev/ramdisk | ram0        | symbolic | Backward compatibility     |
| /dev/ftape   | qft0        | symbolic | Backward compatibility     |
| /dev/bttv0   | video0      | symbolic | Backward compatibility     |
| /dev/radio   | radio0      | symbolic | Backward compatibility     |
| /dev/i2o\*   | /dev/i2o/\* | symbolic | Backward compatibility     |
| /dev/scd?    | sr?         | hard     | Alternate SCSI CD-ROM name |

## Locally defined links

The following links may be established locally to conform to the configuration of the system. This is merely a tabulation of existing practice, and does not constitute a recommendation. However, if they exist, they should have the following uses.

|               |               |          |                          |
|---------------|---------------|----------|--------------------------|
| /dev/mouse    | mouse port    | symbolic | Current mouse device     |
| /dev/tape     | tape device   | symbolic | Current tape device      |
| /dev/cdrom    | CD-ROM device | symbolic | Current CD-ROM device    |
| /dev/cdwriter | CD-writer     | symbolic | Current CD-writer device |
| /dev/scanner  | scanner       | symbolic | Current scanner device   |
| /dev/modem    | modem port    | symbolic | Current dialout device   |
| /dev/root     | root device   | symbolic | Current root filesystem  |
| /dev/swap     | swap device   | symbolic | Current swap device      |

`/dev/modem` should not be used for a modem which supports dialin as well as dialout, as it tends to cause lock file problems. If it exists, `/dev/modem` should point to the appropriate primary TTY device (the use of the alternate callout devices is deprecated).

For SCSI devices, `/dev/tape` and `/dev/cdrom` should point to the *cooked* devices (`/dev/st*` and `/dev/sr*`, respectively), whereas `/dev/cdwriter` and /dev/scanner should point to the appropriate generic SCSI devices (/dev/sg\*).

`/dev/mouse` may point to a primary serial TTY device, a hardware mouse device, or a socket for a mouse driver program (e.g. `/dev/gpmdata`).

## Sockets and pipes

Non-transient sockets and named pipes may exist in /dev. Common entries are:

|              |        |                       |
|--------------|--------|-----------------------|
| /dev/printer | socket | lpd local socket      |
| /dev/log     | socket | syslog local socket   |
| /dev/gpmdata | socket | gpm mouse multiplexer |

## Mount points

The following names are reserved for mounting special filesystems under /dev. These special filesystems provide kernel interfaces that cannot be provided with standard device nodes.

|          |        |                                        |
|----------|--------|----------------------------------------|
| /dev/pts | devpts | PTY slave filesystem                   |
| /dev/shm | tmpfs  | POSIX shared memory maintenance access |

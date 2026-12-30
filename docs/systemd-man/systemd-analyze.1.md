---
title: "systemd-analyze(1)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-analyze.html"
license: "LGPL-2.1-or-later"
summary: "Analyze and debug system manager"
---

# systemd-analyze(1)

systemd-analyze — Analyze and debug system manager

`systemd-analyze [OPTIONS...] [time]`

`systemd-analyze [OPTIONS...] blame`

`systemd-analyze [OPTIONS...] critical-chain [UNIT...]`

`systemd-analyze [OPTIONS...] dump [PATTERN...]`

`systemd-analyze [OPTIONS...] plot [>file.svg]`

`systemd-analyze [OPTIONS...] dot [PATTERN...] [>file.dot]`

`systemd-analyze [OPTIONS...] unit-files`

`systemd-analyze [OPTIONS...] unit-gdb SERVICE`

`systemd-analyze [OPTIONS...] unit-paths`

`systemd-analyze [OPTIONS...] unit-shell SERVICE [COMMAND...]`

`systemd-analyze [OPTIONS...] exit-status [STATUS...]`

`systemd-analyze [OPTIONS...] capability [CAPABILITY... | {-m | --mask} MASK]`

`systemd-analyze [OPTIONS...] condition CONDITION…`

`systemd-analyze [OPTIONS...] syscall-filter [SET…]`

`systemd-analyze [OPTIONS...] filesystems [SET…]`

`systemd-analyze [OPTIONS...] calendar SPEC...`

`systemd-analyze [OPTIONS...] timestamp TIMESTAMP...`

`systemd-analyze [OPTIONS...] timespan SPAN...`

`systemd-analyze [OPTIONS...] cat-config NAME|PATH...`

`systemd-analyze [OPTIONS...] compare-versions VERSION1 [OP] VERSION2`

`systemd-analyze [OPTIONS...] verify FILE...`

`systemd-analyze [OPTIONS...] security [UNIT...]`

`systemd-analyze [OPTIONS...] inspect-elf FILE...`

`systemd-analyze [OPTIONS...] malloc [D-BUS SERVICE...]`

`systemd-analyze [OPTIONS...] fdstore UNIT...`

`systemd-analyze [OPTIONS...] image-policy POLICY...`

`systemd-analyze [OPTIONS...] has-tpm2`

`systemd-analyze [OPTIONS...] identify-tpm2`

`systemd-analyze [OPTIONS...] pcrs [PCR...]`

`systemd-analyze [OPTIONS...] nvpcrs [NVPCR...]`

`systemd-analyze [OPTIONS...] srk [>FILE]`

`systemd-analyze [OPTIONS...] architectures [NAME...]`

`systemd-analyze [OPTIONS...] smbios11`

`systemd-analyze [OPTIONS...] chid`

`systemd-analyze [OPTIONS...] transient-settings TYPE...`

## Parts of this page

- [Description](systemd-analyze.1/description.md)
- [Options](systemd-analyze.1/options.md)
- [Exit status](systemd-analyze.1/exit-status.md)
- [Environment](systemd-analyze.1/environment.md)
- [Examples](systemd-analyze.1/examples.md)
- [See Also](systemd-analyze.1/see-also.md)

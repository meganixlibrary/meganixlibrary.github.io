---
title: "Dash"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dash"
license: "GFDL-1.3-or-later"
categories: ["Command-line shells"]
revision: 857789
updated: "2025-12-20"
---

# Dash

**Related articles**

- [Command-line shell](Command-line_shell.md)
- [Bash](Bash.md)

[Dash (Debian Almquist shell)](https://en.wikipedia.org/wiki/Debian_Almquist_shell) is a modern POSIX-compliant implementation of `/bin/sh` [(sh, Bourne shell)](https://en.wikipedia.org/wiki/Bourne_shell).

Dash is not [Bash](Bash.md) compatible, but Bash tries to be mostly compatible with POSIX, and thus Dash.

Dash shines in:

- Speed of execution. Roughly [4x times faster](https://unix.stackexchange.com/questions/148035/is-dash-or-some-other-shell-faster-than-bash) than Bash and others.
- Very limited resources (disk space, RAM or CPU). As minimalistic as possible - much smaller (134.1 kB vs 6.5 MB installed, 13 kSLOC vs 176 kSLOC) than Bash and others.
- Security. Dash is a long-established, tiny project with simple and long-established functionality; one that is still very much [alive](https://git.kernel.org/cgit/utils/dash/dash.git/log/), and with [many](https://git.kernel.org/cgit/utils/dash/dash.git/stats/?period=q&ofs=10) active developers. Thus, Dash has a much smaller attack surface, while still having many eyes on its code.
- If classic `/bin/sh` needed only.

## Installation

[Install](Help/Reading.md#installation-of-packages) [dash](https://archlinux.org/packages/?name=dash) or [dash-static-musl](https://aur.archlinux.org/packages/dash-static-musl/) (AUR).

## Use Dash as /bin/sh

Most POSIX compliant scripts specify `/bin/sh` at the first line of the script, which means it will run `/bin/sh` as the shell, which by default in Arch is a symlink to `/bin/bash`.

You can re-symlink `/bin/sh` to `/bin/dash`, which can improve system performance, but first you must verify that none of the scripts that are not explicitly `#!/bin/bash` require any of Bash's features and that all `/bin/sh` scripts are safely POSIX compliant.

### Identifying bashisms

Features of bash that are not included in Dash ('bashisms') will not work without being explicitly pointed to `/bin/bash`. The following instructions will allow you to find any scripts that may need modification.

Install [checkbashisms](https://archlinux.org/packages/?name=checkbashisms).

#### Common places to check

- All scripts in PATH with a `#!/bin/sh` shebang:

```
$ IFS=:; grep -Irl '#!/bin/sh' $PATH |xargs -r checkbashisms
```

- `pacman -Qlq` can be used to list all pacman-installed files.

### Relinking /bin/sh

Once you have verified that it will not break any functionality, it should be safe to relink `/bin/sh`. To do so use the following command:

```
# ln -sfT dash /usr/bin/sh
```

Updates of Bash will overwrite `/bin/sh` with the default symlink. To prevent this, use the following [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks), which will relink `/bin/sh` after every affected update:

```
[Trigger]
Type = Package
Operation = Install
Operation = Upgrade
Target = bash

[Action]
Description = Re-pointing /bin/sh symlink to dash...
When = PostTransaction
Exec = /usr/bin/ln -sfT dash /usr/bin/sh
Depends = dash
```

This is provided by [dashbinsh](https://aur.archlinux.org/packages/dashbinsh/) (AUR).

## See also

- <https://lists.archlinux.org/archives/list/arch-dev-public@lists.archlinux.org/thread/5XCHETNECFDGMOJ4CXSS535ZMZ4UFYLZ/>
- <https://launchpad.net/ubuntu/+spec/dash-as-bin-sh>
- <https://wiki.ubuntu.com/DashAsBinSh>

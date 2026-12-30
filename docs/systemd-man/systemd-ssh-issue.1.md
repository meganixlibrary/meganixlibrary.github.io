---
title: "systemd-ssh-issue(1)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-ssh-issue.html"
license: "LGPL-2.1-or-later"
summary: "Generator for SSH login prompt drop-ins"
---

# systemd-ssh-issue(1)

systemd-ssh-issue — Generator for SSH login prompt drop-ins

`/usr/lib/systemd/systemd-ssh-issue [OPTIONS...] make-vsock`

`/usr/lib/systemd/systemd-ssh-issue [OPTIONS...] rm-vsock`

## Description

`systemd-ssh-issue` is a small tool that generates (when called with `make-vsock`) and removes (when called with `rm-vsock`) a `/run/issue.d/50-ssh-vsock.issue` drop-in file in case `AF_VSOCK` support is available in the kernel and the VM environment. The file contains brief information about how to contact the local system via SSH-over-`AF_VSOCK`, in particular it reports the system's `AF_VSOCK` CID. The file is typically read and displayed by [agetty(8)](https://man7.org/linux/man-pages/man8/agetty.8.html) on console or serial login prompts.

This tool is automatically used by [systemd-ssh-generator(8)](systemd-ssh-generator.8.md) in the `AF_VSOCK` socket units it generates.

## Options

The following options are understood:

### `--issue-path=`

Changes the path to the issue file to write to/remove. If not specified, defaults to `/run/issue.d/50-ssh-vsock.issue`. If specified as empty string or `-` writes the issue file contents to standard output.

Added in version 258.

### `-h`, `--help`

Print a short help text and exit.

### `--version`

Print a short version string and exit.

## Exit status

On success, 0 is returned, a non-zero failure code otherwise.

## See Also

[systemd(1)](systemd.1.md), [systemd-ssh-generator(8)](systemd-ssh-generator.8.md), [vsock(7)](https://man7.org/linux/man-pages/man7/vsock.7.html), [ssh(1)](https://man7.org/linux/man-pages/man1/ssh.1.html), [sshd(8)](https://man7.org/linux/man-pages/man8/sshd.8.html), [agetty(8)](https://man7.org/linux/man-pages/man8/agetty.8.html)

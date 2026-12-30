---
title: "Pathname lookup"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/path-lookup.html"
license: "GPL-2.0-only"
---

# Pathname lookup

This write-up is based on three articles published at lwn.net:

- \<https://lwn.net/Articles/649115/> Pathname lookup in Linux
- \<https://lwn.net/Articles/649729/> RCU-walk: faster pathname lookup in Linux
- \<https://lwn.net/Articles/650786/> A walk among the symlinks

Written by Neil Brown with help from Al Viro and Jon Corbet. It has subsequently been updated to reflect changes in the kernel including:

- per-directory parallel name lookup.
- `openat2()` resolution restriction flags.

## Parts of this page

- [Introduction to pathname lookup](path-lookup/introduction-to-pathname-lookup.md)
- [RCU-walk - faster pathname lookup in Linux](path-lookup/rcu-walk---faster-pathname-lookup-in-linux.md)
- [A walk among the symlinks](path-lookup/a-walk-among-the-symlinks.md)

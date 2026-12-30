---
title: "Welcome to BTRFS documentation!"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/index.html"
license: "GPL-2.0-only"
---

# Welcome to BTRFS documentation!

BTRFS is a modern copy on write (COW) filesystem for Linux aimed at implementing advanced features while also focusing on fault tolerance, repair and easy administration. You can read more about the features in the [introduction](Introduction.md) or choose from the pages below. Documentation for command line tools [btrfs(8)](btrfs.md), [mkfs.btrfs(8)](mkfs.btrfs.md) and others is in the [manual pages](man-index.md).

**Overview**

- [Introduction](Introduction.md)
- [Status](Status.md)
- [Manual pages](man-index.md)
- [Administration](Administration.md)
- [Hardware considerations](Hardware.md)
- [Changes (feature/version)](Feature-by-version.md)
- [Changes (kernel/version)](Kernel-by-version.md)
- [Changes (btrfs-progs)](https://btrfs.readthedocs.io/en/latest/CHANGES.html)
- [Contributors](https://btrfs.readthedocs.io/en/latest/Contributors.html)
- [Glossary](Glossary.md)
- [Installation instructions](INSTALL.md)
- [Source repositories](Source-repositories.md)
- [Interoperability](Interoperability.md)

**Features**

- [Common Linux features](Common-features.md)
- [Custom ioctls](Custom-ioctls.md)
- [Auto-repair on read](Auto-repair.md)
- [Balance](Balance.md)
- [Compression](Compression.md)
- [Checksumming](Checksumming.md)
- [Convert](Convert.md)
- [Deduplication](Deduplication.md)
- [Defragmentation](Defragmentation.md)
- [Inline files](Inline-files.md)
- [Quota groups](Qgroups.md)
- [Reflink](Reflink.md)
- [Resize](Resize.md)
- [Scrub](Scrub.md)
- [Seeding device](Seeding-device.md)
- [Send/receive](Send-receive.md)
- [Subpage support](Subpage.md)
- [Subvolumes](Subvolumes.md)
- [Swapfile](Swapfile.md)
- [Tree checker](Tree-checker.md)
- [Trim/discard](Trim.md)
- [Volume management](Volume-management.md)
- [Zoned mode](Zoned-mode.md)

**Developer documentation**

- [Development notes](dev/Development-notes.md)
- [Developer's FAQ](dev/Developer-s-FAQ.md)
- [Conventions and style for documentation](DocConventions.md)
- [Experimental features](dev/Experimental.md)
- [Btrfs design](dev/dev-btrfs-design.md)
- [Btrees](dev/dev-btrees.md)
- [On-disk Format](dev/On-disk-format.md)
- [Send stream format](dev/dev-send-stream.md)
- [JSON output](dev/dev-json.md)
- [Internal APIs](dev/dev-internal-apis.md)
- [Release checklist](dev/ReleaseChecklist.md)
- [Pull request review workflow](dev/GithubReviewWorkflow.md)
- [Command line, formatting, UI guidelines](dev/CmdLineConventions.md)
- [btrfs-ioctl(2)](btrfs-ioctl.md)

## Need help?

Assistance is available from the [#btrfs channel on Libera Chat](https://web.libera.chat/#btrfs) or the [linux-btrfs mailing list](https://subspace.kernel.org/vger.kernel.org.html). Issues with the userspace btrfs tools can be reported to the [btrfs-progs issue tracker on GitHub](https://github.com/kdave/btrfs-progs/issues).

This documentation is still work in progress, not everything from the original wiki <https://btrfs.wiki.kernel.org> has been moved here. Below are starting points for missing contents.

**TODO**

- [Troubleshooting pages](trouble-index.md)

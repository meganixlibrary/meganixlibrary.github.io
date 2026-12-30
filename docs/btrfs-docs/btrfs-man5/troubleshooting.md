---
title: "btrfs(5): Troubleshooting"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#troubleshooting"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): Troubleshooting

If the swapfile activation fails please verify that you followed all the steps above or check the system log (e.g. `dmesg` or `journalctl`) for more information.

Notably, the `swapon` utility exits with a message that does not say what failed:

```none
# swapon /path/swapfile
swapon: /path/swapfile: swapon failed: Invalid argument
```

The specific reason is likely to be printed to the system log by the btrfs module:

```none
# journalctl -t kernel | grep swapfile
kernel: BTRFS warning (device sda): swapfile must have single data profile
```

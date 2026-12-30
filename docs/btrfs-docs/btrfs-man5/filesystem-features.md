---
title: "btrfs(5): FILESYSTEM FEATURES"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#filesystem-features"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): FILESYSTEM FEATURES

The basic set of filesystem features gets extended over time. The backward compatibility is maintained and the features are optional, need to be explicitly asked for so accidental use will not create incompatibilities.

There are several classes and the respective tools to manage the features:

- **at mkfs time only**

  This is namely for core structures, like the b-tree nodesize or checksum algorithm, see [mkfs.btrfs(8)](../mkfs.btrfs.md) for more details.

- **after mkfs, on an unmounted filesystem**

  Features that may optimize internal structures or add new structures to support new functionality, see [btrfstune(8)](../btrfstune.md). The command `btrfs inspect-internal dump-super /dev/sdx` will dump a superblock, you can map the value of *incompat_flags* to the features listed below

- **after mkfs, on a mounted filesystem**

  The features of a filesystem (with a given UUID) are listed in `/sys/fs/btrfs/UUID/features/`, one file per feature. The status is stored inside the file. The value *1* is for enabled and active, while *0* means the feature was enabled at mount time but turned off afterwards.

  Whether a particular feature can be turned on a mounted filesystem can be found in the directory `/sys/fs/btrfs/features/`, one file per feature. The value *1* means the feature can be enabled.

List of features (see also [mkfs.btrfs(8)](../mkfs.btrfs.md) section [FILESYSTEM FEATURES](../mkfs.btrfs.md#filesystem-features)):

- **big_metadata**

  (since: 3.4, not shown since: 6.0)

  the filesystem uses *nodesize* for metadata blocks, this can be bigger than the page size,

- **block_group_tree**

  (since: 6.1)

  block group item representation using a dedicated b-tree, this can greatly reduce mount time for large filesystems

- **compress_lzo**

  (since: 2.6.38)

  the *lzo* compression has been used on the filesystem, either as a mount option or via `btrfs filesystem defrag`.

- **compress_zstd**

  (since: 4.14)

  the *zstd* compression has been used on the filesystem, either as a mount option or via `btrfs filesystem defrag`.

- **default_subvol**

  (since: 2.6.34)

  the default subvolume has been set on the filesystem

- **extended_iref**

  (since: 3.7)

  increased hardlink limit per file in a directory to 65536, older kernels supported a varying number of hardlinks depending on the sum of all file name sizes that can be stored into one metadata block

- **free_space_tree**

  (since: 4.5)

  free space representation using a dedicated b-tree, successor of v1 space cache

- **metadata_uuid**

  (since: 5.0)

  the main filesystem UUID is the metadata_uuid, which stores the new UUID only in the superblock while all metadata blocks still have the UUID set at mkfs time, see [btrfstune(8)](../btrfstune.md) for more

- **mixed_backref**

  (since: 2.6.31)

  the last major disk format change, improved backreferences, now default

- **mixed_groups**

  (since: 2.6.37)

  mixed data and metadata block groups, i.e. the data and metadata are not separated and occupy the same block groups, this mode is suitable for small volumes as there are no constraints how the remaining space should be used (compared to the split mode, where empty metadata space cannot be used for data and vice versa)

  on the other hand, the final layout is quite unpredictable and possibly highly fragmented, which means worse performance

- **no_holes**

  (since: 3.14)

  improved representation of file extents where holes are not explicitly stored as an extent, saves a few percent of metadata if sparse files are used

- **raid1c34**

  (since: 5.5)

  extended RAID1 mode with copies on 3 or 4 devices respectively

- **raid_stripe_tree**

  (since: 6.7, CONFIG_BTRFS_EXPERIMENTAL)

  a separate tree for tracking file extents on RAID profiles

- **RAID56**

  (since: 3.9)

  the filesystem contains or contained a RAID56 profile of block groups

- **remap_tree**

  (since: 7.0, experimental)

  tree with virtual-to-virtual block address mapping

- **rmdir_subvol**

  (since: 4.18)

  indicate that [rmdir(2)](https://man7.org/linux/man-pages/man2/rmdir.2.html) syscall can delete an empty subvolume just like an ordinary directory. Note that this feature only depends on the kernel version.

- **skinny_metadata**

  (since: 3.10)

  reduced-size metadata for extent references, saves a few percent of metadata

- **send_stream_version**

  (since: 5.10)

  number of the highest supported send stream version, experimental features depend on CONFIG_BTRFS_EXPERIMENTAL

- **simple_quota**

  (since: 6.7)

  simplified quota accounting

- **supported_checksums**

  (since: 5.5)

  list of checksum algorithms supported by the kernel module, the respective modules or built-in implementing the algorithms need to be present to mount the filesystem, see section [CHECKSUM ALGORITHMS](checksum-algorithms.md).

- **supported_sectorsizes**

  (since: 5.13)

  list of values that are accepted as sector sizes (`mkfs.btrfs --sectorsize`) by the running kernel

- **supported_rescue_options**

  (since: 5.11)

  list of values for the mount option *rescue* that are supported by the running kernel, see btrfs(5)

- **vefity**

  (since: 5.15, CONFIG_FS_VERITY)

  the fs-verity read-only file-based authenticity protection can be enabled filesystems

- **zoned**

  (since: 5.12, CONFIG_BLK_DEV_ZONED)

  zoned mode is allocation/write friendly to host-managed zoned devices, allocation space is partitioned into fixed-size zones that must be updated sequentially, see section [ZONED MODE](zoned-mode.md)

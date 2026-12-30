---
title: "btrfs(5): COMPRESSION"
source: "btrfs-docs"
url: "https://btrfs.readthedocs.io/en/latest/btrfs-man5.html#compression"
license: "GPL-2.0-only"
part_of: "btrfs-man5.md"
---

# btrfs(5): COMPRESSION

Btrfs supports transparent file compression. There are three algorithms available: ZLIB, LZO and ZSTD (since v4.14), with various levels. The compression happens on the level of file extents and the algorithm is selected by file property, mount option or by a defrag command. You can have a single btrfs mount point that has some files that are uncompressed, some that are compressed with LZO, some with ZLIB, for instance (though you may not want it that way, it is supported).

Once the compression is set, all newly written data will be compressed, i.e. existing data are untouched. Data are split into smaller chunks (128KiB) before compression to make random rewrites possible without a high performance hit. Due to the increased number of extents the metadata consumption is higher. The chunks are compressed in parallel.

The algorithms can be characterized as follows regarding the speed/ratio trade-offs:

- **ZLIB**

  - slower, higher compression ratio
  - levels: 1 to 9, mapped directly, default level is 3
  - good backward compatibility

- **LZO**

  - faster compression and decompression than ZLIB, worse compression ratio, designed to be fast
  - no levels
  - good backward compatibility

- **ZSTD**

  - compression comparable to ZLIB with higher compression/decompression speeds and different ratio
  - levels: -15..15, mapped directly, default is 3
  - support since 4.14
  - levels 1..15 supported since 5.1
  - levels -15..-1 supported since 6.15

The differences depend on the actual data set and cannot be expressed by a single number or recommendation. Higher levels consume more CPU time and may not bring a significant improvement, lower levels are close to real time.

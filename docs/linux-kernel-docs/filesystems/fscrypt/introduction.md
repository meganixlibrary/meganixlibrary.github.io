---
title: "Filesystem-level encryption (fscrypt): Introduction"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/fscrypt.html#introduction"
license: "GPL-2.0-only"
part_of: "filesystems/fscrypt.md"
---

# Filesystem-level encryption (fscrypt): Introduction

fscrypt is a library which filesystems can hook into to support transparent encryption of files and directories.

Note: "fscrypt" in this document refers to the kernel-level portion, implemented in `fs/crypto/`, as opposed to the userspace tool [fscrypt](https://github.com/google/fscrypt). This document only covers the kernel-level portion. For command-line examples of how to use encryption, see the documentation for the userspace tool [fscrypt](https://github.com/google/fscrypt). Also, it is recommended to use the fscrypt userspace tool, or other existing userspace tools such as [fscryptctl](https://github.com/google/fscryptctl) or [Android's key management system](https://source.android.com/security/encryption/file-based), over using the kernel's API directly. Using existing tools reduces the chance of introducing your own security bugs. (Nevertheless, for completeness this documentation covers the kernel's API anyway.)

Unlike dm-crypt, fscrypt operates at the filesystem level rather than at the block device level. This allows it to encrypt different files with different keys and to have unencrypted files on the same filesystem. This is useful for multi-user systems where each user's data-at-rest needs to be cryptographically isolated from the others. However, except for filenames, fscrypt does not encrypt filesystem metadata.

Unlike eCryptfs, which is a stacked filesystem, fscrypt is integrated directly into supported filesystems --- currently ext4, F2FS, UBIFS, and CephFS. This allows encrypted files to be read and written without caching both the decrypted and encrypted pages in the pagecache, thereby nearly halving the memory used and bringing it in line with unencrypted files. Similarly, half as many dentries and inodes are needed. eCryptfs also limits encrypted filenames to 143 bytes, causing application compatibility issues; fscrypt allows the full 255 bytes (NAME_MAX). Finally, unlike eCryptfs, the fscrypt API can be used by unprivileged users, with no need to mount anything.

fscrypt does not support encrypting files in-place. Instead, it supports marking an empty directory as encrypted. Then, after userspace provides the key, all regular files, directories, and symbolic links created in that directory tree are transparently encrypted.

---
title: "Filesystem-level encryption (fscrypt): Encryption policy enforcement"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/fscrypt.html#encryption-policy-enforcement"
license: "GPL-2.0-only"
part_of: "filesystems/fscrypt.md"
---

# Filesystem-level encryption (fscrypt): Encryption policy enforcement

After an encryption policy has been set on a directory, all regular files, directories, and symbolic links created in that directory (recursively) will inherit that encryption policy. Special files --- that is, named pipes, device nodes, and UNIX domain sockets --- will not be encrypted.

Except for those special files, it is forbidden to have unencrypted files, or files encrypted with a different encryption policy, in an encrypted directory tree. Attempts to link or rename such a file into an encrypted directory will fail with EXDEV. This is also enforced during ->lookup() to provide limited protection against offline attacks that try to disable or downgrade encryption in known locations where applications may later write sensitive data. It is recommended that systems implementing a form of "verified boot" take advantage of this by validating all top-level encryption policies prior to access.

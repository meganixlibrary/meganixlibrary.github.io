---
title: "Filesystem-level encryption (fscrypt): Inline encryption support"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/fscrypt.html#inline-encryption-support"
license: "GPL-2.0-only"
part_of: "filesystems/fscrypt.md"
---

# Filesystem-level encryption (fscrypt): Inline encryption support

Many newer systems (especially mobile SoCs) have *inline encryption hardware* that can encrypt/decrypt data while it is on its way to/from the storage device. Linux supports inline encryption through a set of extensions to the block layer called *blk-crypto*. blk-crypto allows filesystems to attach encryption contexts to bios (I/O requests) to specify how the data will be encrypted or decrypted in-line. For more information about blk-crypto, see Documentation/block/inline-encryption.rst.

On supported filesystems (currently ext4 and f2fs), fscrypt can use blk-crypto instead of the kernel crypto API to encrypt/decrypt file contents. To enable this, set CONFIG_FS_ENCRYPTION_INLINE_CRYPT=y in the kernel configuration, and specify the "inlinecrypt" mount option when mounting the filesystem.

Note that the "inlinecrypt" mount option just specifies to use inline encryption when possible; it doesn't force its use. fscrypt will still fall back to using the kernel crypto API on files where the inline encryption hardware doesn't have the needed crypto capabilities (e.g. support for the needed encryption algorithm and data unit size) and where blk-crypto-fallback is unusable. (For blk-crypto-fallback to be usable, it must be enabled in the kernel configuration with CONFIG_BLK_INLINE_ENCRYPTION_FALLBACK=y, and the file must be protected by a raw key rather than a hardware-wrapped key.)

Currently fscrypt always uses the filesystem block size (which is usually 4096 bytes) as the data unit size. Therefore, it can only use inline encryption hardware that supports that data unit size.

Inline encryption doesn't affect the ciphertext or other aspects of the on-disk format, so users may freely switch back and forth between using "inlinecrypt" and not using "inlinecrypt". An exception is that files that are protected by a hardware-wrapped key can only be encrypted/decrypted by the inline encryption hardware and therefore can only be accessed when the "inlinecrypt" mount option is used. For more information about hardware-wrapped keys, see below.

## Hardware-wrapped keys

fscrypt supports using *hardware-wrapped keys* when the inline encryption hardware supports it. Such keys are only present in kernel memory in wrapped (encrypted) form; they can only be unwrapped (decrypted) by the inline encryption hardware and are temporally bound to the current boot. This prevents the keys from being compromised if kernel memory is leaked. This is done without limiting the number of keys that can be used and while still allowing the execution of cryptographic tasks that are tied to the same key but can't use inline encryption hardware, e.g. filenames encryption.

Note that hardware-wrapped keys aren't specific to fscrypt; they are a block layer feature (part of *blk-crypto*). For more details about hardware-wrapped keys, see the block layer documentation at Documentation/block/inline-encryption.rst. The rest of this section just focuses on the details of how fscrypt can use hardware-wrapped keys.

fscrypt supports hardware-wrapped keys by allowing the fscrypt master keys to be hardware-wrapped keys as an alternative to raw keys. To add a hardware-wrapped key with [FS_IOC_ADD_ENCRYPTION_KEY](user-api.md#fs_ioc_add_encryption_key), userspace must specify FSCRYPT_ADD_KEY_FLAG_HW_WRAPPED in the `flags` field of struct fscrypt_add_key_arg and also in the `flags` field of struct fscrypt_provisioning_key_payload when applicable. The key must be in ephemerally-wrapped form, not long-term wrapped form.

Some limitations apply. First, files protected by a hardware-wrapped key are tied to the system's inline encryption hardware. Therefore they can only be accessed when the "inlinecrypt" mount option is used, and they can't be included in portable filesystem images. Second, currently the hardware-wrapped key support is only compatible with [IV_INO_LBLK_64 policies](key-hierarchy.md#iv_ino_lblk_64-policies) and [IV_INO_LBLK_32 policies](key-hierarchy.md#iv_ino_lblk_32-policies), as it assumes that there is just one file contents encryption key per fscrypt master key rather than one per file. Future work may address this limitation by passing per-file nonces down the storage stack to allow the hardware to derive per-file keys.

Implementation-wise, to encrypt/decrypt the contents of files that are protected by a hardware-wrapped key, fscrypt uses blk-crypto, attaching the hardware-wrapped key to the bio crypt contexts. As is the case with raw keys, the block layer will program the key into a keyslot when it isn't already in one. However, when programming a hardware-wrapped key, the hardware doesn't program the given key directly into a keyslot but rather unwraps it (using the hardware's ephemeral wrapping key) and derives the inline encryption key from it. The inline encryption key is the key that actually gets programmed into a keyslot, and it is never exposed to software.

However, fscrypt doesn't just do file contents encryption; it also uses its master keys to derive filenames encryption keys, key identifiers, and sometimes some more obscure types of subkeys such as dirhash keys. So even with file contents encryption out of the picture, fscrypt still needs a raw key to work with. To get such a key from a hardware-wrapped key, fscrypt asks the inline encryption hardware to derive a cryptographically isolated "software secret" from the hardware-wrapped key. fscrypt uses this "software secret" to key its KDF to derive all subkeys other than file contents keys.

Note that this implies that the hardware-wrapped key feature only protects the file contents encryption keys. It doesn't protect other fscrypt subkeys such as filenames encryption keys.

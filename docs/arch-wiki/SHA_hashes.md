---
title: "SHA hashes"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SHA_hashes"
license: "GFDL-1.3-or-later"
categories: ["Cryptography"]
revision: 809028
updated: "2024-05-22"
---

# SHA hashes

**Related articles**

- [Security#Password hashes](Security/passwords.md#password-hashes)

The [Secure Hash Algorithms](https://en.wikipedia.org/wiki/Secure_Hash_Algorithms) (SHA) are a set of [hash functions](https://en.wikipedia.org/wiki/Cryptographic_hash_function), frequently used for a large variety of [purposes](https://en.wikipedia.org/wiki/Cryptographic_hash_function#Applications).

Some examples of usage of the SHA hash functions in Arch Linux are:

- Verifying the integrity of the [Arch Linux ISO](https://archlinux.org/download/#checksums) and [packages](https://wiki.archlinux.org/title/PKGBUILD#Integrity),
- Pinning software revisions with [git](Git.md#revision-selection),
- Securing and verifying cryptographic keys, for example [disc encryption](Dm-crypt/Device_encryption.md#encryption-options-for-luks-mode),
- Data integrity and resource management of file systems, for example [btrfs](Btrfs/usage.md#scrub), and
- Password verification, covered in [Security#Password hashes](Security/passwords.md#password-hashes) and this article for SHA hashes.

## SHA password hashes

By default Arch Linux used [SHA-512](https://en.wikipedia.org/wiki/SHA-2) for passwords with package [shadow](https://archlinux.org/packages/?name=shadow) releases from 4.1.4.3-3 (see [bug 13591](https://bugs.archlinux.org/task/13591#comment85993)) to 4.14.0 (see [yescrypt](https://archlinux.org/news/changes-to-default-password-hashing-algorithm-and-umask-settings/) ). It replaced the older [MD5](https://en.wikipedia.org/wiki/MD5) hash function, which has been found compromised by [collision vulnerabilities](https://en.wikipedia.org/wiki/MD5#Collision_vulnerabilities). See [wikipedia:Secure Hash Algorithms#Comparison of SHA functions](https://en.wikipedia.org/wiki/Secure_Hash_Algorithms#Comparison_of_SHA_functions) for more information.

### Configuration

The SHA-512 password hashing can be configured with the `rounds=N` option to improve [key strengthening](https://en.wikipedia.org/wiki/Key_stretching). For example, `rounds=65536` means that an attacker has to compute 65536 hashes for each password they test against the hash in the `/etc/shadow` password file.

Therefore the attacker will be delayed by a factor of 65536. This also means that your computer must compute 65536 hashes every time you log in, but even on slow computers that takes less than one second.

Since [pam](https://archlinux.org/packages/?name=pam) release 1.6.0 the SHA-512 `rounds` option can be configured by either editing the `/etc/login.defs` file and setting an value for the `SHA_CRYPT_MAX_ROUNDS` parameter, or editing `/etc/pam.d/passwd` and adding the `rounds` with an appropriate value.[\[1\]](https://github.com/linux-pam/linux-pam/pull/642/commits/8d082da1bc993b5b061ae81a9743891328e04ce6)

If you do not use the `rounds` option, PAM will use a [default](https://github.com/linux-pam/linux-pam/blob/1e2c6cecf81dcaeea0c2c9d37bc35eea120cd77d/modules/pam_unix/support.c#L222-L241C15) different to the `5000` rounds example commented in `/etc/login.defs`.

For example:

`/etc/pam.d/passwd`
```
password	required	pam_unix.so sha512 shadow nullok rounds=65536
```

> **Warning:** Explicitly configuring a hash like `sha512` in above example overrides the default `yescrypt` hash for subsequent *passwd* invocations.

For a more detailed explanation of the `/etc/pam.d/passwd` password options check the [pam_unix(8)](https://man.archlinux.org/man/pam_unix.8) man page.

### Usage

Even though you have changed the encryption settings, your passwords are not automatically re-hashed. To fix this, you must reset all user passwords so that they can be re-hashed.

As root issue the following command,

```
# passwd username
```

where `username` is the name of the user whose password you are changing. Then re-enter their current password, and it will be re-hashed.

To verify that your passwords have been re-hashed, check the `/etc/shadow` file as root. Passwords hashed with SHA-256 begin with a `$5`, passwords hashed with SHA-512 will begin with `$6` and yescrypt hashes with `$y`.

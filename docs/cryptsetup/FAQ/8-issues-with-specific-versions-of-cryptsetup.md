---
title: "Frequently Asked Questions Cryptsetup/LUKS: 8. Issues with Specific Versions of cryptsetup"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#8-issues-with-specific-versions-of-cryptsetup"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 8. Issues with Specific Versions of cryptsetup

## 8.1 When using the create command for plain dm-crypt with cryptsetup 1.1.x, the mapping is incompatible and my data is not accessible anymore!

With cryptsetup 1.1.x, the distro maintainer can define different default encryption modes. You can check the compiled-in defaults using "cryptsetup --help". Moreover, the plain device default changed because the old IV mode was vulnerable to a watermarking attack.

If you are using a plain device and you need a compatible mode, just specify cipher, key size and hash algorithm explicitly. For compatibility with cryptsetup 1.0.x defaults, simple use the following:

```
cryptsetup create -c aes-cbc-plain -s 256 -h ripemd160 <name> <dev>
```

LUKS stores cipher and mode in the metadata on disk, avoiding this problem.

## 8.2 cryptsetup on SLED 10 has problems...

SLED 10 is missing an essential kernel patch for dm-crypt, which is broken in its kernel as a result. There may be a very old version of cryptsetup (1.0.x) provided by SLED, which should also not be used anymore as well. My advice would be to drop SLED 10.

## 8.3 Gcrypt 1.6.x and later break Whirlpool

It is the other way round: In gcrypt 1.5.x, Whirlpool is broken and it was fixed in 1.6.0 and later. If you selected whirlpool as hash on creation of a LUKS container, it does not work anymore with the fixed library. This shows one serious risk of using rarely used settings.

Note that at the time this FAQ item was written, 1.5.4 was the latest 1.5.x version and it has the flaw, i.e. works with the old Whirlpool version. Possibly later 1.5.x versions will work as well.

The only two ways to access older LUKS containers created with Whirlpool are to either decrypt with an old gcrypt version that has the flaw or to use a compatibility feature introduced in cryptsetup 1.6.4 and gcrypt 1.6.1 or later. Version 1.6.0 cannot be used.

Steps:

- Make at least a header backup or better, refresh your full backup. (You have a full backup, right? See Item 6.1 and following.)

- Make sure you have cryptsetup 1.6.4 or later and check the gcrypt version:

```
cryptsetup luksDump <your luks device> --debug | grep backend
```

If gcrypt is at version 1.5.x or before:

- Reencrypt the LUKS header with a different hash. (Requires entering all keyslot passphrases. If you do not have all, remove the ones you do not have before.):

```
cryptsetup-reencrypt --keep-key --hash sha256 <your luks device>
```

If gcrypt is at version 1.6.1 or later:

- Patch the hash name in the LUKS header from "whirlpool" to "whirlpool_gcryptbug". This activates the broken implementation. The detailed header layout is in Item 6.12 of this FAQ and in the LUKS on-disk format specification. One way to change the hash is with the following command:

```
echo -n -e 'whirlpool_gcryptbug\0' | dd of=<luks device> bs=1 seek=72 conv=notrunc
```

- You can now open the device again. It is highly advisable to change the hash now with cryptsetup-reencrypt as described above. While you can reencrypt to use the fixed whirlpool, that may not be a good idea as almost nobody seems to use it and hence the long time until the bug was discovered.

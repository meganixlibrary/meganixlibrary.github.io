---
title: "Frequently Asked Questions Cryptsetup/LUKS: 7. Interoperability with other Disk Encryption Tools"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#7-interoperability-with-other-disk-encryption-tools"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 7. Interoperability with other Disk Encryption Tools

## 7.1 What is this section about?

Cryptsetup for plain dm-crypt can be used to access a number of on-disk formats created by tools like loop-aes patched into losetup. This sometimes works and sometimes does not. This section collects insights into what works, what does not and where more information is required.

Additional information may be found in the mailing-list archives, mentioned at the start of this FAQ document. If you have a solution working that is not yet documented here and think a wider audience may be interested, please email the FAQ maintainer.

## 7.2 loop-aes: General observations.

One problem is that there are different versions of losetup around. loop-aes is a patch for losetup. Possible problems and deviations from cryptsetup option syntax include:

- Offsets specified in bytes (cryptsetup: 512 byte sectors)

- The need to specify an IV offset

- Encryption mode needs specifying (e.g. "-c twofish-cbc-plain")

- Key size needs specifying (e.g. "-s 128" for 128 bit keys)

- Passphrase hash algorithm needs specifying

Also note that because plain dm-crypt and loop-aes format does not have metadata, and while the loopAES extension for cryptsetup tries autodetection (see command loopaesOpen), it may not always work. If you still have the old set-up, using a verbosity option (-v) on mapping with the old tool or having a look into the system logs after setup could give you the information you need. Below, there are also some things that worked for somebody.

## 7.3 loop-aes patched into losetup on Debian 5.x, kernel 2.6.32

In this case, the main problem seems to be that this variant of losetup takes the offset (-o option) in bytes, while cryptsetup takes it in sectors of 512 bytes each.

Example: The losetup command

```
losetup -e twofish -o 2560 /dev/loop0 /dev/sdb1
mount /dev/loop0 mount-point
```

translates to

```
cryptsetup create -c twofish -o 5 --skip 5 e1 /dev/sdb1
mount /dev/mapper/e1 mount-point
```

## 7.4 loop-aes with 160 bit key

This seems to be sometimes used with twofish and blowfish and represents a 160 bit ripemed160 hash output padded to 196 bit key length. It seems the corresponding options for cryptsetup are

```
--cipher twofish-cbc-null -s 192 -h ripemd160:20
```

## 7.5 loop-aes v1 format OpenSUSE

Apparently this is done by older OpenSUSE distros and stopped working from OpenSUSE 12.1 to 12.2. One user had success with the following:

```
cryptsetup create <target> <device> -c aes -s 128 -h sha256
```

## 7.6 Kernel encrypted loop device (cryptoloop)

There are a number of different losetup implementations for using encrypted loop devices so getting this to work may need a bit of experimentation.

NOTE: Do NOT use this for new containers! Some of the existing implementations are insecure and future support is uncertain.

Example for a compatible mapping:

```
losetup -e twofish -N /dev/loop0 /image.img
```

translates to

```
cryptsetup create image_plain /image.img -c twofish-cbc-plain -H plain
```

with the mapping being done to /dev/mapper/image_plain instead of to /dev/loop0.

More details:

Cipher, mode and password hash (or no hash):

```
-e cipher [-N]        => -c cipher-cbc-plain -H plain [-s 256]
-e cipher             => -c cipher-cbc-plain -H ripemd160 [-s 256]
```

Key size and offsets (losetup: bytes, cryptsetuop: sectors of 512 bytes):

```
-k 128                 => -s 128
-o 2560                => -o 5 -p 5       # 2560/512 = 5
```

There is no replacement for --pass-fd, it has to be emulated using keyfiles, see the cryptsetup man-page.

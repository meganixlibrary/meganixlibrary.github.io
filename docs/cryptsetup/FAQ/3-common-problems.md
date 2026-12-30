---
title: "Frequently Asked Questions Cryptsetup/LUKS: 3. Common Problems"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#3-common-problems"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 3. Common Problems

## 3.1 My dm-crypt/LUKS mapping does not work! What general steps are there to investigate the problem?

If you get a specific error message, investigate what it claims first. If not, you may want to check the following things.

- Check that "/dev", including "/dev/mapper/control" is there. If it is missing, you may have a problem with the "/dev" tree itself or you may have broken udev rules.

- Check that you have the device mapper and the crypt target in your kernel. The output of "dmsetup targets" should list a "crypt" target. If it is not there or the command fails, add device mapper and crypt-target to the kernel.

- Check that the hash-functions and ciphers you want to use are in the kernel. The output of "cat /proc/crypto" needs to list them.

## 3.2 My dm-crypt mapping suddenly stopped when upgrading cryptsetup.

The default cipher, hash or mode may have changed (the mode changed from 1.0.x to 1.1.x). See under "Issues With Specific Versions of cryptsetup".

## 3.3 When I call cryptsetup from cron/CGI, I get errors about unknown features?

If you get errors about unknown parameters or the like that are not present when cryptsetup is called from the shell, make sure you have no older version of cryptsetup on your system that then gets called by cron/CGI. For example some distributions install cryptsetup into /usr/sbin, while a manual install could go to /usr/local/sbin. As a debugging aid, call "cryptsetup --version" from cron/CGI or the non-shell mechanism to be sure the right version gets called.

## 3.4 Unlocking a LUKS device takes very long. Why?

The unlock time for a key-slot (see Section 5 for an explanation what iteration does) is calculated when setting a passphrase. By default it is 1 second (2 seconds for LUKS2). If you set a passphrase on a fast machine and then unlock it on a slow machine, the unlocking time can be much longer. Also take into account that up to 8 key-slots (LUKS2: up to 32 key-slots) have to be tried in order to find the right one.

If this is the problem, you can add another key-slot using the slow machine with the same passphrase and then remove the old key-slot. The new key-slot will have the unlock time adjusted to the slow machine. Use luksKeyAdd and then luksKillSlot or luksRemoveKey. You can also use the -i option to reduce iteration time (and security level) when setting a passphrase. Default is 1000 (1 sec) for LUKS1 and 2000 (2sec) for LUKS2.

However, this operation will not change volume key iteration count ("MK iterations" for LUKS1, "Iterations" under "Digests" for LUKS2). In order to change that, you will have to backup the data in the LUKS container (i.e. your encrypted data), luksFormat on the slow machine and restore the data. Note that MK iterations are not very security relevant.

## 3.5 "blkid" sees a LUKS UUID and an ext2/swap UUID on the same device. What is wrong?

Some old versions of cryptsetup have a bug where the header does not get completely wiped during LUKS format and an older ext2/swap signature remains on the device. This confuses blkid.

Fix: Wipe the unused header areas by doing a backup and restore of the header with cryptsetup 1.1.x or later:

```
cryptsetup luksHeaderBackup --header-backup-file <file> <device>
cryptsetup luksHeaderRestore --header-backup-file <file> <device>
```

## 3.6 I see a data corruption with the Intel QAT kernel driver; why?

Intel QAT crypto API drivers have severe bugs that are not fixed for years.

If you see data corruption, please disable the QAT in the BIOS or avoid loading kernel Intel QAT drivers (switch to software crypto implementation or AES-NI).

For more info, see posts in dm-devel list <https://lore.kernel.org/dm-devel/?q=intel+qat>

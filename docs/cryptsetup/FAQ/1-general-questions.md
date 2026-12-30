---
title: "Frequently Asked Questions Cryptsetup/LUKS: 1. General Questions"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#1-general-questions"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 1. General Questions

## 1.1 What is this?

This is the FAQ (Frequently Asked Questions) for cryptsetup. It covers Linux disk encryption with plain dm-crypt (one passphrase, no management, no metadata on disk) and LUKS (multiple user keys with one volume key, anti-forensic features, metadata block at start of device, ...). The latest version of this FAQ should usually be available at <https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions>

## 1.2 WARNINGS

LUKS2 COMPATIBILITY: This FAQ was originally written for LUKS1, not LUKS2. Hence regarding LUKS2, some of the answers found here may not apply. Updates for LUKS2 have been done and anything not applying to LUKS2 should clearly say LUKS1. However, this is a Frequently Asked Questions, and questions for LUKS2 are limited at this time or at least those that have reached me are. In the following, "LUKS" refers to both LUKS1 and LUKS2.

The LUKS1 on-disk format specification is at\
<https://cdn.kernel.org/pub/linux/utils/cryptsetup/LUKS_docs/on-disk-format.pdf>\
The LUKS2 on-disk format specification is at\
<https://gitlab.com/cryptsetup/LUKS2-docs>

ATTENTION: If you are going to read just one thing, make it the section on Backup and Data Recovery. By far the most questions on the cryptsetup mailing list are from people that managed to damage the start of their LUKS partitions, i.e. the LUKS header. In most cases, there is nothing that can be done to help these poor souls recover their data. Make sure you understand the problem and limitations imposed by the LUKS security model BEFORE you face such a disaster! In particular, make sure you have a current header backup before doing any potentially dangerous operations. The LUKS2 header should be a bit more resilient as critical data starts later and is stored twice, but you can decidedly still destroy it or a keyslot permanently by accident.

DEBUG COMMANDS: While the --debug and --debug-json options should not leak secret data, "strace" and the like can leak your full passphrase. Do not post an strace output with the correct passphrase to a mailing-list or online! See Item 4.5 for more explanation.

SSDs/FLASH DRIVES: SSDs and Flash are different. Currently it is unclear how to get LUKS or plain dm-crypt to run on them with the full set of security assurances intact. This may or may not be a problem, depending on the attacker model. See Section 5.19.

BACKUP: Yes, encrypted disks die, just as normal ones do. A full backup is mandatory, see Section "6. Backup and Data Recovery" on options for doing encrypted backup.

CLONING/IMAGING: If you clone or image a LUKS container, you make a copy of the LUKS header and the volume key will stay the same! That means that if you distribute an image to several machines, the same volume key will be used on all of them, regardless of whether you change the passphrases. Do NOT do this! If you do, a root-user on any of the machines with a mapped (decrypted) container or a passphrase on that machine can decrypt all other copies, breaking security. See also Item 6.15.

DISTRIBUTION INSTALLERS: Some distribution installers offer to create LUKS containers in a way that can be mistaken as activation of an existing container. Creating a new LUKS container on top of an existing one leads to permanent, complete and irreversible data loss. It is strongly recommended to only use distribution installers after a complete backup of all LUKS containers has been made.

UBUNTU INSTALLER: In particular the Ubuntu installer seems to be quite willing to kill LUKS containers in several different ways. Those responsible at Ubuntu seem not to care very much (it is very easy to recognize a LUKS container), so treat the process of installing Ubuntu as a severe hazard to any LUKS container you may have.

NO WARNING ON NON-INTERACTIVE FORMAT: If you feed cryptsetup from STDIN (e.g. via GnuPG) on LUKS format, it does not give you the warning that you are about to format (and e.g. will lose any pre-existing LUKS container on the target), as it assumes it is used from a script. In this scenario, the responsibility for warning the user and possibly checking for an existing LUKS header is shifted to the script. This is a more general form of the previous item.

LUKS PASSPHRASE IS NOT THE VOLUME KEY: The LUKS passphrase is not used in deriving the volume key. It is used in decrypting a volume key that is randomly selected on header creation. This means that if you create a new LUKS header on top of an old one with exactly the same parameters and exactly the same passphrase as the old one, it will still have a different volume key and your data will be permanently lost.

PASSPHRASE CHARACTER SET: Some people have had difficulties with this when upgrading distributions. It is highly advisable to only use the 95 printable characters from the first 128 characters of the ASCII table, as they will always have the same binary representation. Other characters may have different encoding depending on system configuration and your passphrase will not work with a different encoding. A table of the standardized first 128 ASCII characters can, e.g. be found on <https://en.wikipedia.org/wiki/ASCII>

KEYBOARD NUM-PAD: Apparently some pre-boot authentication environments (these are done by the distro, not by cryptsetup, so complain there) treat digits entered on the num-pad and ones entered regularly different. This may be because the BIOS USB keyboard driver is used and that one may have bugs on some computers. If you cannot open your device in pre-boot, try entering the digits over the regular digit keys.

## 1.3 System specific warnings

- The Ubuntu Natty uinstaller has a "won't fix" defect that may destroy LUKS containers. This is quite old an not relevant for most people. Reference: <https://bugs.launchpad.net/ubuntu/+source/partman-crypto/+bug/420080>

## 1.4 My LUKS-device is broken! Help!

First: Do not panic! In many cases the data is still recoverable. Do not do anything hasty! Steps:

- Take some deep breaths. Maybe add some relaxing music. This may sound funny, but I am completely serious. Often, critical damage is done only after the initial problem.

- Do not reboot. The keys may still be in the kernel if the device is mapped.

- Make sure others do not reboot the system.

- Do not write to your disk without a clear understanding why this will not make matters worse. Do a sector-level backup before any writes. Often you do not need to write at all to get enough access to make a backup of the data.

- Relax some more.

- Read section 6 of this FAQ.

- Ask on the mailing-list if you need more help.

## 1.5 Who wrote this?

Current FAQ maintainer is Arno Wagner <arno@wagner.name>. If you want to send me encrypted email, my current PGP key is DSA key CB5D9718, fingerprint 12D6 C03B 1B30 33BB 13CF B774 E35C 5FA1 CB5D 9718.

Other contributors are listed at the end. If you want to contribute, send your article, including a descriptive headline, to the maintainer, or the dm-crypt mailing list with something like "FAQ ..." in the subject. You can also send more raw information and have me write the section. Please note that by contributing to this FAQ, you accept the license described below.

This work is licensed under a Creative Commons CC-BY-SA-4.0 "Attribution-ShareAlike 4.0 International" license which means distribution is unlimited, you may create derived works, but attributions to original authors and this license statement must be retained and the derived work must be under the same license. See <https://creativecommons.org/licenses/by-sa/4.0/> for more details.

## 1.6 Where is the project website?

There is the project website at <https://gitlab.com/cryptsetup/cryptsetup/> Please do not post questions there, nobody will read them. Use the mailing-list instead.

## 1.7 Is there a mailing-list?

Instructions on how to subscribe to the mailing-list are on the project website. People are generally helpful and friendly on the list.

The question of how to unsubscribe from the list does crop up sometimes. For this you need your list management URL <https://subspace.kernel.org/lists.linux.dev.html>. Go to the URL mentioned in the email and select "unsubscribe".

Alternatively, you can send an empty Email to <cryptsetup+help@lists.linux.dev>. Make sure to send it from your list address.

The mailing list archive is here: <https://lore.kernel.org/cryptsetup/>

The legacy dm-crypt mailing list archive is here: <https://lore.kernel.org/dm-crypt/>

## 1.8 Unsubscribe from the mailing-list

Send mail to <cryptsetup+unsubscribe@lists.linux.dev> from the subscribed account. You will get an email with instructions.

Basically, you just have to respond to it unmodified to get unsubscribed. The listserver admin functions are not very fast. It can take 15 minutes or longer for a reply to arrive (I suspect greylisting is in use), so be patient.

Also note that nobody on the list can unsubscribe you, sending demands to be unsubscribed to the list just annoys people that are entirely blameless for you being subscribed.

If you are subscribed, a subscription confirmation email was sent to your email account and it had to be answered before the subscription went active. The confirmation emails from the listserver have subjects like these (with other numbers):

```
Subject: Confirm subscription to cryptsetup@lists.linux.dev
```

and are sent from <cryptsetup+help@lists.linux.dev>. You should check whether you have anything like it in your sent email folder. If you find nothing and are sure you did not confirm, then you should look into a possible compromise of your email account.

## 1.9 What can I do if cryptsetup is running out of memory?

Memory issues are generally related to the key derivation function. You may be able to tune usage with the options --pbkdf-memory or --pbkdf pbkdf2.

## 1.10 Can cryptsetup be run without root access?

Elevated privileges are required to use cryptsetup and LUKS. Some operations require root access. There are a few features which will work without root access with the right switches but there are caveats.

## 1.11 What are the problems with running as non root?

The first issue is one of permissions to devices. Generally, root or a group such as disk has ownership of the storage devices. The non root user will need write access to the block device used for LUKS.

Next, file locking is managed in /run/cryptsetup. You may use --disable-locks but cryptsetup will no longer protect you from race conditions and problems with concurrent access to the same devices.

Also, device mapper requires root access. cryptsetup uses device mapper to manage the decrypted container.

## 1.12 How can I report an issue in the cryptsetup project?

Before reporting any issue, please be sure you are using the latest upstream version and that you read the documentation (and this FAQ).

If you think you have discovered an issue, please report it through the project issue tracker [New issue](https://gitlab.com/cryptsetup/cryptsetup/issues). For a possible security issue, please use the confidential checkbox.

Please fill in all information requested in the report template (specifically add debug output with all run environment data). Do not trim the output; debug output does not include private data.

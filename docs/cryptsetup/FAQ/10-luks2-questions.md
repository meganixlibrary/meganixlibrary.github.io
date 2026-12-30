---
title: "Frequently Asked Questions Cryptsetup/LUKS: 10. LUKS2 Questions"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#10-luks2-questions"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 10. LUKS2 Questions

## 10.1 Is the cryptography of LUKS2 different?

Mostly not. The header has changed in its structure, but the cryptography is the same. The one exception is that PBKDF2 has been replaced by Argon2 to give better resilience against attacks by graphics cards and other hardware with lots of computing power but limited local memory per computing element.

## 10.2 What new features does LUKS2 have?

There are quite a few. I recommend reading the man-page and the on-disk format specification, see Item 1.2.

To list just some:

- A lot of the metadata is JSON, allowing for easier extension
- Max 32 key-slots per default
- Better protection for bad passphrases now available with Argon2
- Authenticated encryption
- The LUKS2 header is less vulnerable to corruption and has a 2nd copy

## 10.3 Why does LUKS2 need so much memory?

LUKS2 uses Argon2 instead of PBKDF2. That causes the increase in memory. See next item.

## 10.4 Why use Argon2 in LUKS 2 instead of PBKDF2?

LUKS tries to be secure with not-so-good passwords. Bad passwords need to be protected in some way against an attacker that just tries all possible combinations. (For good passwords, you can just wait for the attacker to die of old age...) The situation with LUKS is not quite the same as with a password stored in a database, but there are similarities.

LUKS does not store passwords on disk. Instead, the passwords are used to decrypt the volume-key with it and that one is stored on disk in encrypted form. If you have a good password, with, say, more than 80 bits of entropy, you could just put the password through a single crypto-hash (to turn it into something that can be used as a key) and that would be secure. This is what plain dm-crypt does.

If the password has lower entropy, you want to make this process cost some effort, so that each try takes time and resources and slows the attacker down. LUKS1 uses PBKDF2 for that, adding an iteration count and a salt. The iteration count is per default set to that it takes 1 second per try on the CPU of the device where the respective passphrase was set. The salt is there to prevent precomputation.

The problem with that is that if you use a graphics card, you can massively speed up these computations as PBKDF2 needs very little memory to compute it. A graphics card is (grossly simplified) a mass of small CPUs with some small very fast local memory per CPU and a large slow memory (the 4/6/8 GB a current card may have). If you can keep a computation in the small, CPU-local memory, you can gain a speed factor of 1000 or more when trying passwords with PBKDF2.

Argon2 was created to address this problem. It adds a "large memory property" where computing the result with less memory than the memory parameter requires is massively (exponentially) slowed down. That means, if you set, for example, 4GB of memory, computing Argon2 on a graphics card with around 100kB of memory per "CPU" makes no sense at all because it is far too slow. An attacker has hence to use real CPUs and furthermore is limited by main memory bandwidth.

Hence the large amount of memory used is a security feature and should not be turned off or reduced. If you really (!) understand what you are doing and can assure good passwords, you can either go back to PBKDF2 or set a low amount of memory used for Argon2 when creating the header.

## 10.5 LUKS2 is insecure! It uses less memory than the Argon2 RFC say!

Well, not really. The RFC recommends 6GiB of memory for use with disk encryption. That is a bit insane and something clearly went wrong in the standardization process here. First, that makes Argon2 unusable on any 32 bit Linux and that is clearly a bad thing. Second, there are many small Linux devices around that do not have 6GiB of RAM in the first place. For example, the current Raspberry Pi has 1GB, 2GB or 4GB of RAM, and with the RFC recommendations, none of these could compute Argon2 hashes.

Hence LUKS2 uses a more real-world approach. Iteration is set to a minimum of 4 because there are some theoretical attacks that work up to an iteration count of 3. The thread parameter is set to 4. To achieve 2 second/slot unlock time, LUKS2 adjusts the memory parameter down if needed. In the other direction, it will respect available memory and not exceed it. On a current PC, the memory parameter will be somewhere around 1GB, which should be quite generous. The minimum I was able to set in an experiment with "-i 1" was 400kB of memory and that is too low to be secure. A Raspberry Pi would probably end up somewhere around 50MB (have not tried it) and that should still be plenty.

That said, if you have a good, high-entropy passphrase, LUKS2 is secure with any memory parameter.

## 10.6 How does re-encryption store data while it is running?

All metadata necessary to perform a recovery of said segment (in case of crash) is stored in the LUKS2 metadata area. No matter if the LUKS2 reencryption was run in online or offline mode.

## 10.7 What do I do if re-encryption crashes?

In case of a reencryption application crash, try to close the original device via following command first:

```
cryptsetup close <my_crypt_device>. 
```

Cryptsetup assesses if it's safe to teardown the reencryption device stack or not. It will also cut off I/O (via dm-error mapping) to current hotzone segment (to make later recovery possible). If it can't be torn down, i.e. due to a mounted fs, you must unmount the filesystem first. Never try to tear down reencryption dm devices manually using e.g. dmsetup tool, at least not unless cryptsetup says it's safe to do so. It could damage the data beyond repair.

## 10.8 Do I need to enter two passphrases to recover a crashed re-encryption?

Cryptsetup (command line utility) expects the passphrases to be identical for the keyslot containing old volume key and for the keyslot containing new one. So the recovery happens during normal the "cryptsetup open" operation or the equivalent during boot.

Re-encryption recovery can be also performed in offline mode by the "cryptsetup repair" command.

## 10.9 What is an unbound keyslot and what is it used for?

Quite simply, an 'unbound key' is an independent 'key' stored in a luks2 keyslot that cannot be used to unlock a LUKS2 data device. More specifically, an 'unbound key' or 'unbound luks2 keyslot' contains a secret that is not currently associated with any data/crypt segment (encrypted area) in the LUKS2 'Segments' section (displayed by luksDump).

This is a bit of a more general idea. It basically allows one to use a keyslot as a container for a key to be used in other things than decrypting a data segment.

As of April 2020, the following uses are defined:

1)  LUKS2 re-encryption. The new volume key is stored in an unbound keyslot which becomes a regular LUKS2 keyslot later when re-encryption is finished.

2)  Somewhat similar is the use with a wrapped key scheme (e.g. with the paes cipher). In this case, the VK (Volume Key) stored in a keyslot is an encrypted binary binary blob. The KEK (Key Encryption Key) for that blob may be refreshed (Note that this KEK is not managed by cryptsetup!) and the binary blob gets changed. The KEK refresh process uses an 'unbound keyslot'. First the future effective VK is placed in the unbound keyslot and later it gets turned into the new real VK (and bound to the respective crypt segment).

## 10.10 What about the size of the LUKS2 header\*\*? While the LUKS1 header has a fixed size that is determined by the cipher spec (see Item 6.12), LUKS2 is more variable. The default size is 16MB, but it can be adjusted on creation by using the --luks2-metadata-size and --luks2-keyslots-size options. Refer to the man-page for details. While adjusting the size in an existing LUKS2 container is possible, it is somewhat complicated and risky. My advice is to do a backup, recreate the container with changed parameters and restore that backup. \* \*\*10.11 Does LUKS2 store metadata anywhere except in the header?

It does not. But note that if you use the experimental integrity support, there will be an integrity header as well at the start of the data area and things get a bit more complicated. All metadata will still be at the start of the device, nothing gets stored somewhere in the middle or at the end.

## 10.12 What is a LUKS2 Token?

A LUKS2 token is an object that describes "how to get a passphrase or key" to unlock particular keyslot. A LUKS2 token is stored as json data in the LUKS2 header. The token can be related to all keyslots or a specific one. As the token is stored in JSON formay it is text by default but binary data can be encoded into it according to the JSON conventions.

Documentation on the last changes to LUKS2 tokens can be found in the release notes. As of version 2.4 of cryptsetup, there are significant features. The standard documentation for working with tokens is in the luks2 reference available as PDF on the project page.

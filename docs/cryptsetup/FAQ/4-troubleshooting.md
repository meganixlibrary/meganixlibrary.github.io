---
title: "Frequently Asked Questions Cryptsetup/LUKS: 4. Troubleshooting"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#4-troubleshooting"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 4. Troubleshooting

## 4.1 I get the error "LUKS keyslot x is invalid." What does that mean?

For LUKS1, this means that the given keyslot has an offset that points outside the valid keyslot area. Typically, the reason is a corrupted LUKS1 header because something was written to the start of the device the LUKS1 container is on. For LUKS2, I do not know when this error can happen, but I expect it will be something similar. Refer to Section "Backup and Data Recovery" and ask on the mailing list if you have trouble diagnosing and (if still possible) repairing this.

## 4.2 I cannot unlock my LUKS container! What could be the problem?

First, make sure you have a correct passphrase. Then make sure you have the correct key-map and correct keyboard. And then make sure you have the correct character set and encoding, see also "PASSPHRASE CHARACTER SET" under Section 1.2.

If you are sure you are entering the passphrase right, there is the possibility that the respective key-slot has been damaged. There is no way to recover a damaged key-slot, except from a header backup (see Section 6). For security reasons, there is also no checksum in the key-slots that could tell you whether a key-slot has been damaged. The only checksum present allows recognition of a correct passphrase, but that only works with that correct passphrase and a respective key-slot that is intact.

In order to find out whether a key-slot is damaged one has to look for "non-random looking" data in it. There is a tool that automates this for LUKS1 in the cryptsetup distribution from version 1.6.0 onwards. It is located in misc/keyslot_checker/. Instructions how to use and how to interpret results are in the README file. Note that this tool requires a libcryptsetup from cryptsetup 1.6.0 or later (which means libcryptsetup.so.4.5.0 or later). If the tool complains about missing functions in libcryptsetup, you likely have an earlier version from your distribution still installed. You can either point the symbolic link(s) from libcryptsetup.so.4 to the new version manually, or you can uninstall the distribution version of cryptsetup and re-install that from cryptsetup >= 1.6.0 again to fix this.

## 4.3 Can a bad RAM module cause problems?

LUKS and dm-crypt can give the RAM quite a workout, especially when combined with software RAID. In particular the combination RAID5 + LUKS1 + XFS seems to uncover RAM problems that do not cause obvious problems otherwise. Symptoms vary, but often the problem manifests itself when copying large amounts of data, typically several times larger than your main memory.

Note: One thing you should always do on large data copying or movements is to run a verify, for example with the "-d" option of "tar" or by doing a set of MD5 checksums on the source or target with

```
find . -type f -exec md5sum \{\} \; > checksum-file
```

and then a "md5sum -c checksum-file" on the other side. If you get mismatches here, RAM is the primary suspect. A lesser suspect is an overclocked CPU. I have found countless hardware problems in verify runs after copying data or making backups. Bit errors are much more common than most people think.

Some RAM issues are even worse and corrupt structures in one of the layers. This typically results in lockups, CPU state dumps in the system logs, kernel panic or other things. It is quite possible to have a problem with an encrypted device, but not with an otherwise the same unencrypted device. The reason for that is that encryption has an error amplification property: If you flip one bit in an encrypted data block, the decrypted version has half of its bits flipped. This is actually an important security property for modern ciphers. With the usual modes in cryptsetup (CBC, ESSIV, XTS), you can get a completely changed 512 byte block for a bit error. A corrupt block causes a lot more havoc than the occasionally flipped single bit and can result in various obscure errors.

Note that a verify run on copying between encrypted or unencrypted devices will reliably detect corruption, even when the copying itself did not report any problems. If you find defect RAM, assume all backups and copied data to be suspect, unless you did a verify.

## 4.4 How do I test RAM?

First you should know that overclocking often makes memory problems worse. So if you overclock (which I strongly recommend against in a system holding data that has any worth), run the tests with the overclocking active.

There are two good options. One is Memtest86+ and the other is "memtester" by Charles Cazabon. Memtest86+ requires a reboot and then takes over the machine, while memtester runs from a root-shell. Both use different testing methods and I have found problems fast with either one that the other needed long to find. I recommend running the following procedure until the first error is found:

- Run Memtest86+ for one cycle

- Run memtester for one cycle (shut down as many other applications as possible and use the largest memory area you can get)

- Run Memtest86+ for 24h or more

- Run memtester for 24h or more

If all that does not produce error messages, your RAM may be sound, but I have had one weak bit in the past that Memtest86+ needed around 60 hours to find. If you can reproduce the original problem reliably, a good additional test may be to remove half of the RAM (if you have more than one module) and try whether the problem is still there and if so, try with the other half. If you just have one module, get a different one and try with that. If you do overclocking, reduce the settings to the most conservative ones available and try with that.

## 4.5 Is there a risk using debugging tools like strace?

There most definitely is. A dump from strace and friends can contain all data entered, including the full passphrase. Example with strace and passphrase "test":

```
> strace cryptsetup luksOpen /dev/sda10 c1
...
read(6, "test\n", 512)                  = 5
...
```

Depending on different factors and the tool used, the passphrase may also be encoded and not plainly visible. Hence it is never a good idea to give such a trace from a live container to anybody. Recreate the problem with a test container or set a temporary passphrase like "test" and use that for the trace generation. Item 2.6 explains how to create a loop-file backed LUKS container that may come in handy for this purpose.

See also Item 6.10 for another set of data you should not give to others.

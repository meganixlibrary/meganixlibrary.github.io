---
title: "Frequently Asked Questions Cryptsetup/LUKS: 6. Backup and Data Recovery"
source: "cryptsetup"
url: "https://gitlab.com/cryptsetup/cryptsetup/-/blob/v2.8.8/FAQ.md#6-backup-and-data-recovery"
license: "CC-BY-SA-4.0"
part_of: "FAQ.md"
---

# Frequently Asked Questions Cryptsetup/LUKS: 6. Backup and Data Recovery

## 6.1 Why do I need Backup?

First, disks die. The rate for well-treated (!) disk is about 5% per year, which is high enough to worry about. There is some indication that this may be even worse for some SSDs. This applies both to LUKS and plain dm-crypt partitions.

Second, for LUKS, if anything damages the LUKS header or the key-stripe area then decrypting the LUKS device can become impossible. This is a frequent occurrence. For example an accidental format as FAT or some software overwriting the first sector where it suspects a partition boot sector typically makes a LUKS1 partition permanently inaccessible. See more below on LUKS header damage.

So, data-backup in some form is non-optional. For LUKS, you may also want to store a header backup in some secure location. This only needs an update if you change passphrases.

## 6.2 How do I backup a LUKS header?

While you could just copy the appropriate number of bytes from the start of the LUKS partition, the best way is to use command option "luksHeaderBackup" of cryptsetup. This protects also against errors when non-standard parameters have been used in LUKS partition creation.\
Example:

```
cryptsetup luksHeaderBackup --header-backup-file <file> <device>
```

To restore, use the inverse command, i.e.

```
cryptsetup luksHeaderRestore --header-backup-file <file> <device>
```

If you are unsure about a header to be restored, make a backup of the current one first! You can also test the header-file without restoring it by using the --header option for a detached header like this:

```
cryptsetup --header <file> luksOpen <device> </dev/mapper/name>
```

If that unlocks your key-slot, you are good. Do not forget to close the device again.

Under some circumstances (damaged header), this fails. Then use the following steps in case it is LUKS1:

First determine the volume (volume) key size:

```
cryptsetup luksDump <device>
```

gives a line of the form

```
MK bits:        <bits>
```

with bits equal to 256 for the old defaults and 512 for the new defaults. 256 bits equals a total header size of 1'052'672 Bytes and 512 bits one of 2MiB. (See also Item 6.12) If luksDump fails, assume 2MiB, but be aware that if you restore that, you may also restore the first 1M or so of the filesystem. Do not change the filesystem if you were unable to determine the header size! With that, restoring a too-large header backup is still safe.

Second, dump the header to file. There are many ways to do it, I prefer the following:

```
head -c 1052672 <device>  >  header_backup.dmp
```

or

```
head -c 2M <device>  >  header_backup.dmp
```

for a 2MiB header. Verify the size of the dump-file to be sure.

To restore such a backup, you can try luksHeaderRestore or do a more basic

```
cat header_backup.dmp  >  <device>
```

## 6.3 How do I test for a LUKS header?

Use

```
cryptsetup -v isLuks <device>
```

on the device. Without the "-v" it just signals its result via exit-status. You can also use the more general test

```
blkid -p <device>
```

which will also detect other types and give some more info. Omit "-p" for old versions of blkid that do not support it.

## 6.4 How do I backup a LUKS or dm-crypt partition?

There are two options, a sector-image and a plain file or filesystem backup of the contents of the partition. The sector image is already encrypted, but cannot be compressed and contains all empty space. The filesystem backup can be compressed, can contain only part of the encrypted device, but needs to be encrypted separately if so desired.

A sector-image will contain the whole partition in encrypted form, for LUKS the LUKS header, the keys-slots and the data area. It can be done under Linux e.g. with dd_rescue (for a direct image copy) and with "cat" or "dd". Examples:

```
cat /dev/sda10 > sda10.img
dd_rescue /dev/sda10 sda10.img
```

You can also use any other backup software that is capable of making a sector image of a partition. Note that compression is ineffective for encrypted data, hence it does not make sense to use it.

For a filesystem backup, you decrypt and mount the encrypted partition and back it up as you would a normal filesystem. In this case the backup is not encrypted, unless your encryption method does that. For example you can encrypt a backup with "tar" as follows with GnuPG:

```
tar cjf - <path> | gpg --cipher-algo AES -c - > backup.tbz2.gpg
```

And verify the backup like this if you are at "path":

```
cat backup.tbz2.gpg | gpg - | tar djf -
```

Note: Always verify backups, especially encrypted ones!

There is one problem with verifying like this: The kernel may still have some files cached and in fact verify them against RAM or may even verify RAM against RAM, which defeats the purpose of the exercise. The following command empties the kernel caches:

```
echo 3 > /proc/sys/vm/drop_caches
```

Run it after backup and before verify.

In both cases GnuPG will ask you interactively for your symmetric key. The verify will only output errors. Use "tar dvjf -" to get all comparison results. To make sure no data is written to disk unencrypted, turn off swap if it is not encrypted before doing the backup.

Restore works like certification with the 'd' ('difference') replaced by 'x' ('eXtract'). Refer to the man-page of tar for more explanations and instructions. Note that with default options tar will overwrite already existing files without warning. If you are unsure about how to use tar, experiment with it in a location where you cannot do damage.

You can of course use different or no compression and you can use an asymmetric key if you have one and have a backup of the secret key that belongs to it.

A second option for a filesystem-level backup that can be used when the backup is also on local disk (e.g. an external USB drive) is to use a LUKS container there and copy the files to be backed up between both mounted containers. Also see next item.

## 6.5 Do I need a backup of the full partition? Would the header and key-slots not be enough?

Backup protects you against two things: Disk loss or corruption and user error. By far the most questions on the dm-crypt mailing list about how to recover a damaged LUKS partition are related to user error. For example, if you create a new filesystem on a non-mapped LUKS container, chances are good that all data is lost permanently.

For this case, a header+key-slot backup would often be enough. But keep in mind that a well-treated (!) HDD has roughly a failure risk of 5% per year. It is highly advisable to have a complete backup to protect against this case.

## 6.6 What do I need to backup if I use "decrypt_derived"?

This is a script in Debian, intended for mounting /tmp or swap with a key derived from the volume key of an already decrypted device. If you use this for an device with data that should be persistent, you need to make sure you either do not lose access to that volume key or have a backup of the data. If you derive from a LUKS device, a header backup of that device would cover backing up the volume key. Keep in mind that this does not protect against disk loss.

Note: If you recreate the LUKS header of the device you derive from (using luksFormat), the volume key changes even if you use the same passphrase(s) and you will not be able to decrypt the derived device with the new LUKS header.

## 6.7 Does a backup compromise security?

Depends on how you do it. However if you do not have one, you are going to eventually lose your encrypted data.

There are risks introduced by backups. For example if you change/disable a key-slot in LUKS, a binary backup of the partition will still have the old key-slot. To deal with this, you have to be able to change the key-slot on the backup as well, securely erase the backup or do a filesystem-level backup instead of a binary one.

If you use dm-crypt, backup is simpler: As there is no key management, the main risk is that you cannot wipe the backup when wiping the original. However wiping the original for dm-crypt should consist of forgetting the passphrase and that you can do without actual access to the backup.

In both cases, there is an additional (usually small) risk with binary backups: An attacker can see how many sectors and which ones have been changed since the backup. To prevent this, use a filesystem level backup method that encrypts the whole backup in one go, e.g. as described above with tar and GnuPG.

My personal advice is to use one USB disk (low value data) or three disks (high value data) in rotating order for backups, and either use independent LUKS partitions on them, or use encrypted backup with tar and GnuPG.

If you do network-backup or tape-backup, I strongly recommend to go the filesystem backup path with independent encryption, as you typically cannot reliably delete data in these scenarios, especially in a cloud setting. (Well, you can burn the tape if it is under your control...)

## 6.8 What happens if I overwrite the start of a LUKS partition or damage the LUKS header or key-slots?

There are two critical components for decryption: The salt values in the key-slot descriptors of the header and the key-slots. For LUKS2 they are a bit better protected. but for LUKS1, these are right in the first sector. If the salt values are overwritten or changed, nothing (in the cryptographically strong sense) can be done to access the data, unless there is a backup of the LUKS header. If a key-slot is damaged, the data can still be read with a different key-slot, if there is a remaining undamaged and used key-slot. Note that in order to make a key-slot completely unrecoverable, changing about 4-6 bits in random locations of its 128kiB size is quite enough.

## 6.9 What happens if I (quick) format a LUKS partition?

I have not tried the different ways to do this, but very likely you will have written a new boot-sector, which in turn overwrites the LUKS header, including the salts, making your data permanently irretrievable, unless you have a LUKS header backup. For LUKS2 this may still be recoverable without that header backup, for LUKS1 it is not. You may also damage the key-slots in part or in full. See also last item.

## 6.10 How do I recover the volume key from a mapped LUKS1 container?

Note: LUKS2 uses the kernel keyring to store keys and hence this procedure does not work unless you have explicitly disabled the use of the keyring with "--disable-keyring" on opening.

This is typically only needed if you managed to damage your LUKS1 header, but the container is still mapped, i.e. "luksOpen"ed. It also helps if you have a mapped container that you forgot or do not know a passphrase for (e.g. on a long running server.)

WARNING: Things go wrong, do a full backup before trying this!

WARNING: This exposes the volume key of the LUKS1 container. Note that both ways to recreate a LUKS header with the old volume key described below will write the volume key to disk. Unless you are sure you have securely erased it afterwards, e.g. by writing it to an encrypted partition, RAM disk or by erasing the filesystem you wrote it to by a complete overwrite, you should change the volume key afterwards. Changing the volume key requires a full data backup, luksFormat and then restore of the backup. Alternatively the tool cryptsetup-reencrypt from the cryptsetup package can be used to change the volume key (see its man-page), but a full backup is still highly recommended.

First, there is a script by Milan that automates the whole process, except generating a new LUKS1 header with the old volume key (it prints the command for that though):

<https://gitlab.com/cryptsetup/cryptsetup/blob/main/misc/luks-header-from-active>

You can also do this manually. Here is how:

- Get the volume key from the device mapper. This is done by the following command. Substitute c5 for whatever you mapped to:

```
# dmsetup table --target crypt --showkey /dev/mapper/c5

Result:
0 200704 crypt aes-cbc-essiv:sha256
a1704d9715f73a1bb4db581dcacadaf405e700d591e93e2eaade13ba653d0d09
0 7:0 4096
```

The result is actually one line, wrapped here for clarity. The long hex string is the volume key.

- Convert the volume key to a binary file representation. You can do this manually, e.g. with hexedit. You can also use the tool "xxd" from vim like this:

```
echo "a1704d9....53d0d09" | xxd -r -p > <volume-key-file>
```

- Do a luksFormat to create a new LUKS1 header.

  NOTE: If your header is intact and you just forgot the passphrase, you can just set a new passphrase, see next sub-item.

Unmap the device before you do that (luksClose). Then do

```
cryptsetup luksFormat --volume-key-file=<volume-key-file> <luks device>
```

Note that if the container was created with other than the default settings of the cryptsetup version you are using, you need to give additional parameters specifying the deviations. If in doubt, try the script by Milan. It does recover the other parameters as well.

Side note: This is the way the decrypt_derived script gets at the volume key. It just omits the conversion and hashes the volume key string.

- If the header is intact and you just forgot the passphrase, just set a new passphrase like this:

```
cryptsetup luksAddKey --volume-key-file=<volume-key-file> <luks device>
```

You may want to disable the old one afterwards.

## 6.11 What does the on-disk structure of dm-crypt look like?

There is none. dm-crypt takes a block device and gives encrypted access to each of its blocks with a key derived from the passphrase given. If you use a cipher different than the default, you have to specify that as a parameter to cryptsetup too. If you want to change the password, you basically have to create a second encrypted device with the new passphrase and copy your data over. On the plus side, if you accidentally overwrite any part of a dm-crypt device, the damage will be limited to the area you overwrote.

## 6.12 What does the on-disk structure of LUKS1 look like?

Note: For LUKS2, refer to the LUKS2 document referenced in Item 1.2

A LUKS1 partition consists of a header, followed by 8 key-slot descriptors, followed by 8 key slots, followed by the encrypted data area.

Header and key-slot descriptors fill the first 592 bytes. The key-slot size depends on the creation parameters, namely on the number of anti-forensic stripes, key material offset and volume key size.

With the default parameters, each key-slot is a bit less than 128kiB in size. Due to sector alignment of the key-slot start, that means the key block 0 is at offset 0x1000-0x20400, key block 1 at offset 0x21000-0x40400, and key block 7 at offset 0xc1000-0xe0400. The space to the next full sector address is padded with zeros. Never used key-slots are filled with what the disk originally contained there, a key-slot removed with "luksRemoveKey" or "luksKillSlot" gets filled with 0xff. Due to 2MiB default alignment, start of the data area for cryptsetup 1.3 and later is at 2MiB, i.e. at 0x200000. For older versions, it is at 0x101000, i.e. at 1'052'672 bytes, i.e. at 1MiB + 4096 bytes from the start of the partition. Incidentally, "luksHeaderBackup" for a LUKS container created with default parameters dumps exactly the first 2MiB (or 1'052'672 bytes for headers created with cryptsetup versions \< 1.3) to file and "luksHeaderRestore" restores them.

For non-default parameters, you have to figure out placement yourself. "luksDump" helps. See also next item. For the most common non-default settings, namely aes-xts-plain with 512 bit key, the offsets are: 1st keyslot 0x1000-0x3f800, 2nd keyslot 0x40000-0x7e000, 3rd keyslot 0x7e000-0xbd800, ..., and start of bulk data at 0x200000.

The exact specification of the format is here: <https://gitlab.com/cryptsetup/cryptsetup/wikis/Specification>

For your convenience, here is the LUKS1 header with hex offsets.\
NOTE: The spec counts key-slots from 1 to 8, but the cryptsetup tool counts from 0 to 7. The numbers here refer to the cryptsetup numbers.

```
Refers to LUKS1 On-Disk Format Specification Version 1.2.3

LUKS1 header:

offset  length  name             data type  description
-----------------------------------------------------------------------
0x0000   0x06   magic            byte[]     'L','U','K','S', 0xba, 0xbe
     0      6
0x0006   0x02   version          uint16_t   LUKS version
     6      3
0x0008   0x20   cipher-name      char[]     cipher name spec.
     8     32
0x0028   0x20   cipher-mode      char[]     cipher mode spec.
    40     32
0x0048   0x20   hash-spec        char[]     hash spec.
    72     32
0x0068   0x04   payload-offset   uint32_t   bulk data offset in sectors
   104      4                               (512 bytes per sector)
0x006c   0x04   key-bytes        uint32_t   number of bytes in key
   108      4
0x0070   0x14   mk-digest        byte[]     volume key checksum
   112     20                               calculated with PBKDF2
0x0084   0x20   mk-digest-salt   byte[]     salt for PBKDF2 when
   132     32                               calculating mk-digest
0x00a4   0x04   mk-digest-iter   uint32_t   iteration count for PBKDF2
   164      4                               when calculating mk-digest
0x00a8   0x28   uuid             char[]     partition UUID
   168     40
0x00d0   0x30   key-slot-0       key slot   key slot 0
   208     48
0x0100   0x30   key-slot-1       key slot   key slot 1
   256     48
0x0130   0x30   key-slot-2       key slot   key slot 2
   304     48
0x0160   0x30   key-slot-3       key slot   key slot 3
   352     48
0x0190   0x30   key-slot-4       key slot   key slot 4
   400     48
0x01c0   0x30   key-slot-5       key slot   key slot 5
   448     48
0x01f0   0x30   key-slot-6       key slot   key slot 6
   496     48
0x0220   0x30   key-slot-7       key slot   key slot 7
   544     48


Key slot:

offset  length  name                  data type  description
-------------------------------------------------------------------------
0x0000   0x04   active                uint32_t   key slot enabled/disabled
     0      4
0x0004   0x04   iterations            uint32_t   PBKDF2 iteration count
     4      4
0x0008   0x20   salt                  byte[]     PBKDF2 salt
     8     32
0x0028   0x04   key-material-offset   uint32_t   key start sector
    40      4                                    (512 bytes/sector)
0x002c   0x04   stripes               uint32_t   number of anti-forensic
    44      4                                    stripes
```

## 6.13 What is the smallest possible LUKS1 container?

Note: From cryptsetup 1.3 onwards, alignment is set to 1MB. With modern Linux partitioning tools that also align to 1MB, this will result in alignment to 2k sectors and typical Flash/SSD sectors, which is highly desirable for a number of reasons. Changing the alignment is not recommended.

That said, with default parameters, the data area starts at exactly 2MB offset (at 0x101000 for cryptsetup versions before 1.3). The smallest data area you can have is one sector of 512 bytes. Data areas of 0 bytes can be created, but fail on mapping.

While you cannot put a filesystem into something this small, it may still be used to contain, for example, key. Note that with current formatting tools, a partition for a container this size will be 3MiB anyways. If you put the LUKS container into a file (via losetup and a loopback device), the file needs to be 2097664 bytes in size, i.e. 2MiB

- 512B.

The two ways to influence the start of the data area are key-size and alignment.

For alignment, you can go down to 1 on the parameter. This will still leave you with a data-area starting at 0x101000, i.e. 1MiB+4096B (default parameters) as alignment will be rounded up to the next multiple of 8 (i.e. 4096 bytes) If in doubt, do a dry-run on a larger file and dump the LUKS header to get actual information.

For key-size, you can use 128 bit (e.g. AES-128 with CBC), 256 bit (e.g. AES-256 with CBC) or 512 bit (e.g. AES-256 with XTS mode). You can do 64 bit (e.g. blowfish-64 with CBC), but anything below 128 bit has to be considered insecure today.

Example 1 - AES 128 bit with CBC:

```
cryptsetup luksFormat -s 128 --align-payload=8 <device>
```

This results in a data offset of 0x81000, i.e. 516KiB or 528384 bytes. Add one 512 byte sector and the smallest LUKS container size with these parameters is 516KiB + 512B or 528896 bytes.

Example 2 - Blowfish 64 bit with CBC (WARNING: insecure):

```
cryptsetup luksFormat -c blowfish -s 64 --align-payload=8 /dev/loop0
```

This results in a data offset of 0x41000, i.e. 260kiB or 266240 bytes, with a minimal LUKS1 container size of 260kiB + 512B or 266752 bytes.

## 6.14 I think this is overly complicated. Is there an alternative?

Not really. Encryption comes at a price. You can use plain dm-crypt to simplify things a bit. It does not allow multiple passphrases, but on the plus side, it has zero on disk description and if you overwrite some part of a plain dm-crypt partition, exactly the overwritten parts are lost (rounded up to full sectors).

## 6.15 Can I clone a LUKS container?

You can, but it breaks security, because the cloned container has the same header and hence the same volume key. Even if you change the passphrase(s), the volume key stays the same. That means whoever has access to one of the clones can decrypt them all, completely bypassing the passphrases.

While you can use cryptsetup-reencrypt to change the volume key, this is probably more effort than to create separate LUKS containers in the first place.

The right way to do this is to first luksFormat the target container, then to clone the contents of the source container, with both containers mapped, i.e. decrypted. You can clone the decrypted contents of a LUKS container in binary mode, although you may run into secondary issues with GUIDs in filesystems, partition tables, RAID-components and the like. These are just the normal problems binary cloning causes.

Note that if you need to ship (e.g.) cloned LUKS containers with a default passphrase, that is fine as long as each container was individually created (and hence has its own volume key). In this case, changing the default passphrase will make it secure again.

## 6.16 How to convert the printed volume key to a raw one?

A volume key printed via something like:

```
cryptsetup --dump-volume-key luksDump /dev/<device> >volume-key
```

(i.e. without using `--volume-key-file`), which gives something like:

```
LUKS header information for /dev/<device>
Cipher name:    aes
Cipher mode:    xts-plain64
Payload offset: 32768
UUID:           6e914442-e8b5-4eb5-98c4-5bf0cf17ecad
MK bits:        512
MK dump:    e0 3f 15 c2 0f e5 80 ab 35 b4 10 03 ae 30 b9 5d 
        4c 0d 28 9e 1b 0f e3 b0 50 57 ef d4 4d 53 a0 12 
        b7 4e 43 a1 20 7e c5 02 1f f1 f5 08 04 3c f5 20 
        a6 0b 23 f6 7b 53 55 aa 22 d8 aa 02 e0 2f d5 04 
```

can be converted to the raw volume key for example via:

```
sed -E -n '/^MK dump:\t/,/^[^\t]/{0,/^MK dump:\t/s/^MK dump://; /^([^\t].*)?$/q; s/\t+//p;};' volume-key  |  xxd -r -p
```

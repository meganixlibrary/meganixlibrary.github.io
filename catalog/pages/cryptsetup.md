# cryptsetup manual pages and FAQ: the pages

The manual pages of cryptsetup 2.8.8 (cryptsetup, its commands such as open, luksFormat, luksAddKey and reencrypt, integritysetup, veritysetup) and the cryptsetup FAQ about disk encryption with LUKS and dm-crypt: setup, common problems, security, backup and recovery.

- Source: `cryptsetup`, kind `linux`, written by the project it describes.
- Pages: 45 in `docs/cryptsetup/`, 423 kB.
- Licence: GPL-2.0-or-later AND CC-BY-SA-4.0, text in [LICENSES/cryptsetup.txt](../../LICENSES/cryptsetup.txt).
- Upstream: <https://gitlab.com/cryptsetup/cryptsetup>, revision `f1dbcce19071` of 2026-09-07.

A start page comes first. Then come the pages that the page above them lists, in its order, and then the rest in the order of their paths. What is in a folder is under the page of that folder.

- [cryptsetup(8)](../../docs/cryptsetup/cryptsetup.8.md): utility for configuring and managing encrypted storage devices
- [cryptsetup-benchmark(8)](../../docs/cryptsetup/cryptsetup-benchmark.8.md): benchmarks ciphers and KDF
- [cryptsetup-bitlkDump(8)](../../docs/cryptsetup/cryptsetup-bitlkDump.8.md): dump the header information of a BITLK (BitLocker compatible) device
- [cryptsetup-close(8)](../../docs/cryptsetup/cryptsetup-close.8.md): removes the existing mapping \<name> (and the associated key)
- [cryptsetup-config(8)](../../docs/cryptsetup/cryptsetup-config.8.md): set permanent configuration options (store to LUKS header)
- [cryptsetup-convert(8)](../../docs/cryptsetup/cryptsetup-convert.8.md): converts the device between LUKS1 and LUKS2 format
- [cryptsetup-erase(8)](../../docs/cryptsetup/cryptsetup-erase.8.md): erase all keyslots
- [cryptsetup-fvault2Dump(8)](../../docs/cryptsetup/cryptsetup-fvault2Dump.8.md): dump the header information of a FVAULT2 (FileVault2 compatible) device
- [cryptsetup-isLuks(8)](../../docs/cryptsetup/cryptsetup-isLuks.8.md): check if a device is a LUKS device
- [cryptsetup-luksAddKey(8)](../../docs/cryptsetup/cryptsetup-luksAddKey.8.md): add a new passphrase
- [cryptsetup-luksChangeKey(8)](../../docs/cryptsetup/cryptsetup-luksChangeKey.8.md): change an existing passphrase
- [cryptsetup-luksConvertKey(8)](../../docs/cryptsetup/cryptsetup-luksConvertKey.8.md): converts an existing LUKS2 keyslot to new PBKDF parameters
- [cryptsetup-luksDump(8)](../../docs/cryptsetup/cryptsetup-luksDump.8.md): dump the header information of a LUKS device
- [cryptsetup-luksFormat(8)](../../docs/cryptsetup/cryptsetup-luksFormat.8.md): initialize a LUKS partition and set the initial passphrase
- [cryptsetup-luksHeaderBackup(8)](../../docs/cryptsetup/cryptsetup-luksHeaderBackup.8.md): store a binary backup of the LUKS header and keyslot area
- [cryptsetup-luksHeaderRestore(8)](../../docs/cryptsetup/cryptsetup-luksHeaderRestore.8.md): restore a binary backup of the LUKS header and keyslot area
- [cryptsetup-luksKillSlot(8)](../../docs/cryptsetup/cryptsetup-luksKillSlot.8.md): wipe a keyslot from the LUKS device
- [cryptsetup-luksRemoveKey(8)](../../docs/cryptsetup/cryptsetup-luksRemoveKey.8.md): remove the supplied passphrase from the LUKS device
- [cryptsetup-luksResume(8)](../../docs/cryptsetup/cryptsetup-luksResume.8.md): resume a suspended device and reinstate the key
- [cryptsetup-luksSuspend(8)](../../docs/cryptsetup/cryptsetup-luksSuspend.8.md): suspends an active device and wipes the key
- [cryptsetup-luksUUID(8)](../../docs/cryptsetup/cryptsetup-luksUUID.8.md): print or set the UUID of a LUKS device
- [cryptsetup-open(8)](../../docs/cryptsetup/cryptsetup-open.8.md): open an encrypted device and create a mapping with a specified name
- [cryptsetup-reencrypt(8)](../../docs/cryptsetup/cryptsetup-reencrypt.8.md): reencrypt LUKS encrypted volumes in-place
- [cryptsetup-refresh(8)](../../docs/cryptsetup/cryptsetup-refresh.8.md): refresh parameters of an active mapping
- [cryptsetup-repair(8)](../../docs/cryptsetup/cryptsetup-repair.8.md): repair the device metadata
- [cryptsetup-resize(8)](../../docs/cryptsetup/cryptsetup-resize.8.md): resize an active mapping
- [cryptsetup-ssh(8)](../../docs/cryptsetup/cryptsetup-ssh.8.md): manage LUKS2 SSH token
- [cryptsetup-status(8)](../../docs/cryptsetup/cryptsetup-status.8.md): report the status for a mapping
- [cryptsetup-tcryptDump(8)](../../docs/cryptsetup/cryptsetup-tcryptDump.8.md): dump the header information of a TCRYPT (TrueCrypt or VeraCrypt compatible) device
- [cryptsetup-token(8)](../../docs/cryptsetup/cryptsetup-token.8.md): manage LUKS2 tokens
- [Frequently Asked Questions Cryptsetup/LUKS](../../docs/cryptsetup/FAQ.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 1. General Questions](../../docs/cryptsetup/FAQ/1-general-questions.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 2. Setup](../../docs/cryptsetup/FAQ/2-setup.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 3. Common Problems](../../docs/cryptsetup/FAQ/3-common-problems.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 4. Troubleshooting](../../docs/cryptsetup/FAQ/4-troubleshooting.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 5. Security Aspects](../../docs/cryptsetup/FAQ/5-security-aspects.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 6. Backup and Data Recovery](../../docs/cryptsetup/FAQ/6-backup-and-data-recovery.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 7. Interoperability with other Disk Encryption Tools](../../docs/cryptsetup/FAQ/7-interoperability-with-other-disk-encryption-tools.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 8. Issues with Specific Versions of cryptsetup](../../docs/cryptsetup/FAQ/8-issues-with-specific-versions-of-cryptsetup.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 9. The Initrd question](../../docs/cryptsetup/FAQ/9-the-initrd-question.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 10. LUKS2 Questions](../../docs/cryptsetup/FAQ/10-luks2-questions.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: 11. References and Further Reading](../../docs/cryptsetup/FAQ/11-references-and-further-reading.md)
  - [Frequently Asked Questions Cryptsetup/LUKS: A. Contributors](../../docs/cryptsetup/FAQ/a-contributors.md)
- [integritysetup(8)](../../docs/cryptsetup/integritysetup.8.md): utility for configuring and managing dm-integrity devices
- [veritysetup(8)](../../docs/cryptsetup/veritysetup.8.md): utility for configuring and managing dm-verity devices

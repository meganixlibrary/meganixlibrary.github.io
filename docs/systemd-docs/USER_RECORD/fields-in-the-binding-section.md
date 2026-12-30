---
title: "JSON User Records: Fields in the binding section"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#fields-in-the-binding-section"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Fields in the binding section

As mentioned, the `binding` section contains additional fields about the user record, that bind it to the local system. These fields are generally used by a local user manager (such as `systemd-homed.service`) to add in fields that make sense in a local context but not necessarily in a global one. For example, a user record that contains no `uid` field in the regular section is likely extended with one in the `binding` section to assign a local UID if no global UID is defined.

All fields in the `binding` section only make sense in a local context and are suppressed when the user record is ported between systems. The `binding` section is generally persisted on the system but not in the home directories themselves and the home directory is supposed to be fully portable and thus not contain the information that `binding` is supposed to contain that binds the portable record to a specific system.

The `binding` sub-object on the top-level user record object is keyed by the machine ID the binding is intended for, which point to an object with the fields of the bindings. These fields generally match fields that may also be defined in the `regular` and `perMachine` sections, however override both. Usually, the `binding` value should not contain settings different from those set via `regular` or `perMachine`, however this might happen if some settings are not supported locally (think: `fscrypt` is recorded as intended storage mechanism in the `regular` section, but the local kernel does not support `fscrypt`, hence `directory` was chosen as implicit fallback), or have been changed in the `regular` section through updates (e.g. a home directory was created with `luks` as storage mechanism but later the user record was updated to prefer `subvolume`, which however doesn't change the actual storage used already which is pinned in the `binding` section).

The following fields are defined in the `binding` section. They all have an identical format and override their equally named counterparts in the `regular` and `perMachine` sections:

`blobDirectory`, `imagePath`, `homeDirectory`, `partitionUuid`, `luksUuid`, `fileSystemUuid`, `uid`, `gid`, `storage`, `fileSystemType`, `luksCipher`, `luksCipherMode`, `luksVolumeKeySize`.

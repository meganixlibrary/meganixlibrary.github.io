---
title: "JSON User Records: Fields in the signature section"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#fields-in-the-signature-section"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Fields in the signature section

As mentioned, the `signature` section of the user record may contain one or more cryptographic signatures of the user record. Like all others, this section is optional, and only used when cryptographic validation of user records shall be used. Specifically, all user records managed by `systemd-homed.service` will carry such signatures and the service refuses managing user records that come without signature or with signatures not recognized by any locally defined public key.

The `signature` field in the top-level user record object is an array of objects. Each object encapsulates one signature and has two fields: `data` and `key` (both are strings). The `data` field contains the actual signature, encoded in Base64, the `key` field contains a copy of the public key whose private key was used to make the signature, in PEM format. Currently only signatures with Ed25519 keys are defined.

Before signing the user record should be brought into "normalized" form, i.e. the keys in all objects should be sorted alphabetically. All redundant white-space and newlines should be removed and the JSON text then signed.

The signatures only cover the `regular`, `perMachine` and `privileged` sections of the user records, all other sections (include `signature` itself), are removed before the signature is calculated.

Rationale for signing and threat model: while a multi-user operating system like Linux strives for being sufficiently secure even after a user acquired a local login session reality tells us this is not the case. Hence it is essential to restrict carefully which users may gain access to a system and which ones shall not. A minimal level of trust must be established between system, user record and the user themselves before a log-in request may be permitted. In particular if the home directory is provided in its own LUKS2 encapsulated file system it is essential this trust is established before the user logs in (and hence the file system mounted), since file system implementations on Linux are well known to be relatively vulnerable to rogue disk images. User records and home directories in many context are expected to be something shareable between multiple systems, and the transfer between them might not happen via exclusively trusted channels. Hence it's essential that the user record is not manipulated between uses. Finally, resource management (which may be done by the various fields of the user record) is security sensitive, since it should forcefully lock the user into the assigned resource usage and not allow them to use more. The requirement of being able to trust the user record data combined with the potential transfer over untrusted channels suggest a cryptographic signature mechanism where only user records signed by a recognized key are permitted to log in locally.

Note that other mechanisms for establishing sufficient trust exist too, and are perfectly valid as well. For example, systems like LDAP/ActiveDirectory generally insist on user record transfer from trusted servers via encrypted TLS channels only. Or traditional UNIX users created locally in `/etc/passwd` never exist outside of the local trusted system, hence transfer and trust in the source are not an issue. The major benefit of operating with signed user records is that they are self-sufficiently trusted, not relying on a secure channel for transfer, and thus being compatible with a more distributed model of home directory transfer, including on USB sticks and such.

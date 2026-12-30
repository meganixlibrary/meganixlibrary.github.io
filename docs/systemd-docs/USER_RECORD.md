---
title: "JSON User Records"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
---

# JSON User Records

systemd optionally processes user records that go beyond the classic UNIX (or glibc NSS) `struct passwd`. Various components of systemd are able to provide and consume records in a more extensible format of a dictionary of key/value pairs, encoded as JSON.

Specifically:

1.  [`systemd-homed.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-homed.service.html) manages `human` user home directories and embeds these JSON records directly in the home directory images (see [Home Directories](HOME_DIRECTORY.md) for details).

2.  [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) processes these JSON records for users that log in, and applies various settings to the activated session, including environment variables, nice levels and more.

3.  [`systemd-logind.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-logind.service.html) processes these JSON records of users that log in, and applies various resource management settings to the per-user slice units it manages. This allows setting global limits on resource consumption by a specific user.

4.  [`nss-systemd`](https://www.freedesktop.org/software/systemd/man/latest/nss-systemd.html) is a glibc NSS module that synthesizes classic NSS records from these JSON records, providing full backwards compatibility with the classic UNIX APIs both for look-up and enumeration.

5.  The service manager (PID 1) exposes dynamic users (i.e. users synthesized as effect of `DynamicUser=` in service unit files) as these advanced JSON records, making them discoverable to the rest of the system.

6.  [`systemd-userdbd.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-userdbd.service.html) is a small service that can translate UNIX/glibc NSS records to these JSON user records. It also provides a unified [Varlink](https://varlink.org/) API for querying and enumerating records of this type, optionally acquiring them from various other services.

JSON user records may contain various fields that are not available in `struct passwd`, and are extensible for other applications. For example, the record may contain information about:

1.  Additional security credentials (PKCS#11 security token information, biometrical authentication information, SSH public key information)

2.  Additional user metadata, such as a picture, email address, location string, preferred language or timezone

3.  Resource Management settings (such as CPU/IO weights, memory and tasks limits, classic UNIX resource limits or nice levels)

4.  Runtime parameters such as environment variables or the `nodev`, `noexec`, `nosuid` flags to use for the home directory

5.  Information about where to mount the home directory from

And various other things. The record is intended to be extensible, for example the following extensions are envisioned:

1.  Windows network credential information

2.  Information about default IMAP, SMTP servers to use for this user

3.  Parental control information to enforce on this user

4.  Default parameters for backup applications and similar

Similar to JSON User Records there are also [JSON Group Records](GROUP_RECORD.md) that encapsulate UNIX groups.

JSON User Records are not suitable for storing all identity information about the user, such as binary data or large unstructured blobs of text. These parts of a user's identity should be stored in the [Blob Directories](USER_RECORD_BLOB_DIRS.md).

JSON User Records may be transferred or written to disk in various protocols and formats. To inquire about such records defined on the local system use the [User/Group Lookup API via Varlink](USER_GROUP_API.md). User/group records may also be dropped in number of drop-in directories as files. See [`nss-systemd(8)`](https://www.freedesktop.org/software/systemd/man/latest/nss-systemd.html) for details.

## Parts of this page

- [Why JSON?](USER_RECORD/why-json.md)
- [General Structure](USER_RECORD/general-structure.md)
- [Fields in the regular section](USER_RECORD/fields-in-the-regular-section.md)
- [Fields in the privileged section](USER_RECORD/fields-in-the-privileged-section.md)
- [Fields in the perMachine section](USER_RECORD/fields-in-the-permachine-section.md)
- [Fields in the binding section](USER_RECORD/fields-in-the-binding-section.md)
- [Fields in the status section](USER_RECORD/fields-in-the-status-section.md)
- [Fields in the signature section](USER_RECORD/fields-in-the-signature-section.md)
- [Fields in the secret section](USER_RECORD/fields-in-the-secret-section.md)
- [Mapping to struct passwd and struct spwd](USER_RECORD/mapping-to-struct-passwd-and-struct-spwd.md)
- [Extending These Records](USER_RECORD/extending-these-records.md)
- [Examples](USER_RECORD/examples.md)

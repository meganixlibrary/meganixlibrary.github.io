---
title: "JSON User Records: General Structure"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#general-structure"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: General Structure

The JSON user records generated and processed by systemd follow a general structure, consisting of seven distinct "sections". Specifically:

1.  Various fields are placed at the top-level of user record (the `regular` section). These are generally fields that shall apply unconditionally to the user in all contexts, are portable and not security sensitive.

2.  A number of fields are located in the `privileged` section (a sub-object of the user record). Fields contained in this object are security sensitive, i.e. contain information that the user and the administrator should be able to see, but other users should not. In many ways this matches the data stored in `/etc/shadow` in classic Linux user accounts, i.e. includes password hashes and more. Algorithmically, when a user record is passed to an untrusted client, by monopolizing such sensitive records in a single object field we can easily remove it from view.

3.  A number of fields are located in objects inside the `perMachine` section (an array field of the user record). Primarily these are resource management-related fields, as those tend to make sense on a specific system only, e.g. limiting a user's memory use to 1G only makes sense on a specific system that has more than 1G of memory. Each object inside the `perMachine` array comes with a `matchMachineId` or `matchHostname` field which indicate which systems to apply the listed settings to. Note that many fields accepted in the `perMachine` section can also be set at the top level (the `regular` section), where they define the fallback if no matching object in `perMachine` is found.

4.  Various fields are located in the `binding` section (a sub-sub-object of the user record; an intermediary object is inserted which is keyed by the machine ID of the host). Fields included in this section "bind" the object to a specific system. They generally include non-portable information about paths or UID assignments, that are true on a specific system, but not necessarily on others, and which are managed automatically by some user record manager (such as `systemd-homed`). Data in this section is considered part of the user record only in the local context, and is generally not ported to other systems. Due to that it is not included in the reduced user record the cryptographic signature defined in the `signature` section is calculated on. In `systemd-homed` this section is also removed when the user's record is stored in the `~/.identity` file in the home directory, so that every system with access to the home directory can manage these `binding` fields individually. Typically, the binding section is persisted to the local disk.

5.  Various fields are located in the `status` section (a sub-sub-object of the user record, also with an intermediary object between that is keyed by the machine ID, similar to the way the `binding` section is organized). This section is augmented during runtime only, and never persisted to disk. The idea is that this section contains information about current runtime resource usage (for example: currently used disk space of the user), that changes dynamically but is otherwise immediately associated with the user record and for many purposes should be considered to be part of the user record.

6.  The `signature` section contains one or more cryptographic signatures of a reduced version of the user record. This is used to ensure that only user records defined by a specific source are accepted on a system, by validating the signature against the set of locally accepted signature public keys. The signature is calculated from the JSON user record with all sections removed, except for `regular`, `privileged`, `perMachine`. Specifically, `binding`, `status`, `signature` itself and `secret` are removed first and thus not covered by the signature. This section is optional, and is only used when cryptographic validation of user records is required (as it is by `systemd-homed.service` for example).

7.  The `secret` section contains secret user credentials, such as password or PIN information. This data is never persisted, and never returned when user records are inquired by a client, privileged or not. This data should only be included in a user record very briefly, for example when certain very specific operations are executed. For example, in tools such as `systemd-homed` this section may be included in user records, when creating a new home directory, as passwords and similar credentials need to be provided to encrypt the home directory with.

Here's a tabular overview of the sections and their properties:

| Section | Included in Signature | Persistent | Security Sensitive | Contains Host-Specific Data |
|----|----|----|----|----|
| regular | yes | yes | no | no |
| privileged | yes | yes | yes | no |
| perMachine | yes | yes | no | yes |
| binding | no | yes | no | yes |
| status | no | no | no | yes |
| signature | no | yes | no | no |
| secret | no | no | yes | no |

Note that services providing user records to the local system are free to manage only a subset of these sections and never include the others in them. For example, a service that has no concept of signed records (for example because the records it manages are inherently trusted anyway) does not have to bother with the `signature` section. A service that only defines records in a strictly local context and without signatures doesn't have to deal with the `perMachine` or `binding` sections and can include its data exclusively in the regular section. A service that uses a separate, private channel for authenticating users (or that doesn't have a concept of authentication at all) does not need to be concerned with the `secret` section of user records, as the fields included therein are only useful when executing authentication operations natively against JSON user records.

The `systemd-homed` manager uses all seven sections for various purposes. Inside the home directories (and if the LUKS2 backend is used, also in the LUKS2 header) a user record containing the `regular`, `privileged`, `perMachine` and `signature` sections is stored. `systemd-homed` also stores a version of the record on the host, with the same four sections and augmented with an additional, fifth `binding` section. When a local client enquires about a user record managed by `systemd-homed` the service will add in some additional information about the user and home directory in the `status` section — this version is only transferred via IPC and never written to disk. Finally the `secret` section is used during authentication operations via IPC to transfer the user record along with its authentication tokens in one go.

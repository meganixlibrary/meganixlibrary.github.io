---
title: "systemd.exec(5): Credentials"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#Credentials"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): Credentials

## `LoadCredential=ID[:PATH]`, `LoadCredentialEncrypted=ID[:PATH]`

Pass a credential to the unit. Credentials are limited-size binary or textual objects that may be passed to unit processes. They are primarily intended for passing cryptographic keys (both public and private) or certificates, user account information or identity information from host to services, but can be freely used to pass any kind of limited-size information to a service. The data is accessible from the unit's processes via the file system, at a read-only location that (if possible and permitted) is backed by non-swappable memory. The data is only accessible to the user associated with the unit, via the `User=`/`DynamicUser=` settings (as well as the superuser). When available, the location of credentials is exported as the `$CREDENTIALS_DIRECTORY` environment variable to the unit's processes.

The `LoadCredential=` setting takes a textual ID to use as name for a credential plus a file system path, separated by a colon. The ID must be a short ASCII string suitable as filename in the filesystem, and may be chosen freely by the user. If the specified path is absolute it is opened as regular file and the credential data is read from it. If the absolute path refers to an `AF_UNIX` stream socket in the file system a connection is made to it (once at process invocation) and the credential data read from the connection, providing an easy IPC integration point for dynamically transferring credentials from other services.

If the specified path is not absolute and itself qualifies as valid credential identifier it is attempted to find a credential that the service manager itself received under the specified name — which may be used to propagate credentials from an invoking environment (e.g. a container manager that invoked the service manager) into a service. If no matching passed credential is found, the system service manager will search the directories `/etc/credstore/`, `/run/credstore/` and `/usr/lib/credstore/` for files under the credential's name — which hence are recommended locations for credential data on disk. If `LoadCredentialEncrypted=` is used `/run/credstore.encrypted/`, `/etc/credstore.encrypted/`, and `/usr/lib/credstore.encrypted/` are searched as well. The per-user service manager will search `$XDG_CONFIG_HOME/credstore/`, `$XDG_RUNTIME_DIR/credstore/`, `$HOME/.local/lib/credstore/` (and the counterparts ending with `…/credstore.encrypted/`) instead. The [systemd-path(1)](../systemd-path.1.md) tool may be used to query the precise credential store search path.

If the file system path is omitted it is chosen identical to the credential name, i.e. this is a terse way to declare credentials to inherit from the service manager or credstore directories into a service. This option may be used multiple times, each time defining an additional credential to pass to the unit.

Note that if the path is not specified or a valid credential identifier is given, i.e. in the above two cases, a missing credential is not considered fatal.

If an absolute path referring to a directory is specified, every file in that directory (recursively) will be loaded as a separate credential. The ID for each credential will be the provided ID suffixed with `_$FILENAME` (e.g., `Key_file1`). When loading from a directory, symlinks will be ignored.

The contents of the file/socket may be arbitrary binary or textual data, including newline characters and `NUL` bytes.

The `LoadCredentialEncrypted=` setting is identical to `LoadCredential=`, except that the credential data is decrypted and authenticated before being passed on to the executed processes. Specifically, the referenced path should refer to a file or socket with an encrypted credential, as implemented by [systemd-creds(1)](../systemd-creds.1.md). This credential is loaded, decrypted, authenticated and then passed to the application in plaintext form, in the same way a regular credential specified via `LoadCredential=` would be. A credential configured this way may be symmetrically encrypted/authenticated with a secret key derived from the system's TPM2 security chip, or with a secret key stored in `/var/lib/systemd/credential.secret`, or with both. Using encrypted and authenticated credentials improves security as credentials are not stored in plaintext and only authenticated and decrypted into plaintext the moment a service requiring them is started. Moreover, credentials may be bound to the local hardware and installations, so that they cannot easily be analyzed offline, or be generated externally. See [systemd.resource-control(5)](../systemd.resource-control.5.md) for the details about `DevicePolicy=` or `DeviceAllow=`.

Note that encrypted credentials targeted for services of the per-user service manager must be encrypted with `systemd-creds encrypt --user`, and those for the system service manager without the `--user` switch. Encrypted credentials are always targeted to a specific user or the system as a whole, and it is ensured that per-user service managers cannot decrypt secrets intended for the system or for other users.

The credential files/IPC sockets must be accessible to the service manager, but do not have to be directly accessible to the unit's processes: the credential data is read and copied into separate, read-only copies for the unit that are accessible to appropriately privileged processes. This is particularly useful in combination with `DynamicUser=` as this way privileged data can be made available to processes running under a dynamic UID (i.e. not a previously known one) without having to open up access to all users.

In order to reference the path a credential may be read from within a `ExecStart=` command line use `${CREDENTIALS_DIRECTORY}/mycred`, e.g. `ExecStart=cat ${CREDENTIALS_DIRECTORY}/mycred`. In order to reference the path a credential may be read from within a `Environment=` line use `%d/mycred`, e.g. `Environment=MYCREDPATH=%d/mycred`. For system services the path may also be referenced as `/run/credentials/UNITNAME` in cases where no interpolation is possible, e.g. configuration files of software that does not yet support credentials natively. `$CREDENTIALS_DIRECTORY` is considered the primary interface to look for credentials, though, since it also works for user services.

Currently, an accumulated credential size limit of 1 MB per unit is enforced.

The service manager itself may receive system credentials that can be propagated to services from a hosting container manager or VM hypervisor. See the [Container Interface](https://systemd.io/CONTAINER_INTERFACE) documentation for details about the former. For the latter, pass [DMI/SMBIOS](https://www.dmtf.org/standards/smbios) OEM string table entries (field type 11) with a prefix of `io.systemd.credential:` or `io.systemd.credential.binary:`. In both cases a key/value pair separated by `=` is expected. In the latter case, the right-hand side is Base64 decoded when parsed (thus permitting binary data to be passed in). Example [qemu](https://www.qemu.org/docs/master/system/index.html) switch: `-smbios type=11,value=io.systemd.credential:xx=yy`, or `-smbios type=11,value=io.systemd.credential.binary:rick=TmV2ZXIgR29ubmEgR2l2ZSBZb3UgVXA=`. Alternatively, use the `qemu` `fw_cfg` node `opt/io.systemd.credentials/`. Example `qemu` switch: `-fw_cfg name=opt/io.systemd.credentials/mycred,string=supersecret`. They may also be passed from the UEFI firmware environment via [systemd-stub(7)](../systemd-stub.7.md), from the initrd (see [systemd(1)](../systemd.1.md)), or be specified on the kernel command line using the `systemd.set_credential=` and `systemd.set_credential_binary=` switches (see [systemd(1)](../systemd.1.md) – this is not recommended since unprivileged userspace can read the kernel command line).

If referencing an `AF_UNIX` stream socket to connect to, the connection will originate from an abstract namespace socket, that includes information about the unit and the credential ID in its socket name. Use [getpeername(2)](https://man7.org/linux/man-pages/man2/getpeername.2.html) to query this information. The returned socket name is formatted as `NUL` *`RANDOM`* `/unit/` *`UNIT`* `/` *`ID`*, i.e. a `NUL` byte (as required for abstract namespace socket names), followed by a random string (consisting of alphadecimal characters), followed by the literal string `/unit/`, followed by the requesting unit name, followed by the literal character `/`, followed by the textual credential ID requested. Example: `\0adf9d86b6eda275e/unit/foobar.service/credx` in case the credential `credx` is requested for a unit `foobar.service`. This functionality is useful for using a single listening socket to serve credentials to multiple consumers.

For further information see [System and Service Credentials](https://systemd.io/CREDENTIALS) documentation.

Added in version 247.

## `ImportCredential=GLOB`

Pass one or more credentials to the unit. Takes a credential name for which we will attempt to find a credential that the service manager itself received under the specified name — which may be used to propagate credentials from an invoking environment (e.g. a container manager that invoked the service manager) into a service. If the credential name is a glob, all credentials matching the glob are passed to the unit. Matching credentials are searched for in the system credentials, the encrypted system credentials, and under `/etc/credstore/`, `/run/credstore/`, `/usr/lib/credstore/`, `/run/credstore.encrypted/`, `/etc/credstore.encrypted/`, and `/usr/lib/credstore.encrypted/` in that order. When multiple credentials of the same name are found, the first one found is used.

The globbing expression implements a restrictive subset of [glob(7)](https://man7.org/linux/man-pages/man7/glob.7.html): only a single trailing `*` wildcard may be specified. Both `?` and `[]` wildcards are not permitted, nor are `*` wildcards anywhere except at the end of the glob expression.

Optionally, the credential name or glob may be followed by a colon followed by a rename pattern. If specified, all credentials matching the credential name or glob are renamed according to the given pattern. For example, if `ImportCredential=my.original.cred:my.renamed.cred` is specified, the service manager will read the `my.original.cred` credential and make it available as the `my.renamed.cred` credential to the service. Similarly, if `ImportCredential=my.original.*:my.renamed.` is specified, the service manager will read all credentials starting with `my.original.` and make them available as `my.renamed.xxx` to the service.

If `ImportCredential=` is specified multiple times and multiple credentials end up with the same name after renaming, the first one is kept and later ones are dropped.

When multiple credentials of the same name are found, credentials found by `LoadCredential=` and `LoadCredentialEncrypted=` take priority over credentials found by `ImportCredential=`.

Note that if decryption or authentication of a credential picked up as result of `ImportCredential=` fails it will be skipped gracefully (a warning is generated, but the credential will not be made available to the invoked service). This is different for those configured via `SetCredentialEncrypted=`/`LoadCredentialEncrypted=`, where failed decryption/authentication will result in service failure.

Added in version 254.

## `SetCredential=ID:VALUE`, `SetCredentialEncrypted=ID:VALUE`

The `SetCredential=` setting is similar to `LoadCredential=` but accepts a literal value to use as data for the credential, instead of a file system path to read the data from. Do not use this option for data that is supposed to be secret, as it is accessible to unprivileged processes via IPC. It's only safe to use this for user IDs, public key material and similar non-sensitive data. For everything else use `LoadCredential=`. In order to embed binary data into the credential data use C-style escaping (i.e. `\n` to embed a newline, or `\x00` to embed a `NUL` byte).

The `SetCredentialEncrypted=` setting is identical to `SetCredential=` but expects an encrypted credential in literal form as value. This allows embedding confidential credentials securely directly in unit files. Use [systemd-creds(1)](../systemd-creds.1.md)' `-p` switch to generate suitable `SetCredentialEncrypted=` lines directly from plaintext credentials. For further details see `LoadCredentialEncrypted=` above.

When multiple credentials of the same name are found, credentials found by `LoadCredential=`, `LoadCredentialEncrypted=` and `ImportCredential=` take priority over credentials found by `SetCredential=`. As such, `SetCredential=` will act as default if no credentials are found by any of the former. In this case, not being able to retrieve the credential from the path specified in `LoadCredential=` or `LoadCredentialEncrypted=` is not considered fatal.

Added in version 247.

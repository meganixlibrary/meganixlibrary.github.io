---
title: "JSON User Records: Fields in the regular section"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#fields-in-the-regular-section"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Fields in the regular section

As mentioned, the `regular` section's fields are placed at the top level object. The following fields are currently defined:

`userName` → The UNIX user name for this record. Takes a string with a valid UNIX user name. This field is the only mandatory field, all others are optional. Corresponds with the `pw_name` field of `struct passwd` and the `sp_namp` field of `struct spwd` (i.e. the shadow user record stored in `/etc/shadow`). See [User/Group Name Syntax](../USER_NAMES.md) for the (relaxed) rules the various systemd components enforce on user/group names.

`realm` → The "realm" a user is defined in. This concept allows distinguishing users with the same name that originate in different organizations or installations. This should take a string in DNS domain syntax, but doesn't have to refer to an actual DNS domain (though it is recommended to use one for this). The idea is that the user `lpoetter` in the `redhat.com` realm might be distinct from the same user in the `poettering.hq` realm. User records for the same user name that have different realm fields are considered referring to different users. When updating a user record it is required that any new version has to match in both `userName` and `realm` field. This field is optional, when unset the user should not be considered part of any realm. A user record with a realm set is never compatible (for the purpose of updates, see above) with a user record without one set, even if the `userName` field matches.

`aliases` → An array of strings, each being a valid UNIX user name. If specified, a list of additional UNIX user names this record shall be known under. These are *alias* names only, the name in `userName` is always the primary name. Typically, a user record that carries this field shall be retrievable and resolvable under every name listed here, pretty much everywhere the primary user name is. If logging in is attempted via an alias name it should be normalized to the primary name.

`uuid` -> A string containing a lowercase UUID that identifies this user. The UUID should be assigned to the user at creation, be the same across multiple machines, and never change (even if the user's username, realm, or other identifying attributes change). When the user database is backed by Microsoft Active Directory, this field should contain the value from the [objectGUID](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-ada3/937eb5c6-f6b3-4652-a276-5d6bb8979658) attribute. The same UUID can be retrieved via `mbr_uid_to_uuid` on macOS.

`blobDirectory` → The absolute path to a world-readable copy of the user's blob directory. See [Blob Directories](../USER_RECORD_BLOB_DIRS.md) for more details.

`blobManifest` → An object, which maps valid blob directory filenames (see [Blob Directories](../USER_RECORD_BLOB_DIRS.md) for requirements) to SHA256 hashes formatted as hex strings. This exists for the purpose of including the contents of the blob directory in the record's signature. Managers that support blob directories and utilize signed user records (like `systemd-homed`) should use this field to verify the contents of the blob directory whenever appropriate.

`realName` → The real name of the user, a string. This should contain the user's real ("human") name, and corresponds loosely to the GECOS field of classic UNIX user records. When converting a `struct passwd` to a JSON user record this field is initialized from GECOS (i.e. the `pw_gecos` field), and vice versa when converting back. That said, unlike GECOS this field is supposed to contain only the real name and no other information. This field must not contain control characters (such as `\n`) or colons (`:`), since those are used as record separators in classic `/etc/passwd` files and similar formats.

`emailAddress` → The email address of the user, formatted as string. [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) initializes the `$EMAIL` environment variable from this value for all login sessions.

`iconName` → The name of an icon picked by the user, for example for the purpose of an avatar. This must be a string, and should follow the semantics defined in the [Icon Naming Specification](https://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).

`location` → A free-form location string describing the location of the user, if that is applicable. It's probably wise to use a location string processable by geo-location subsystems, but this is not enforced nor required. Example: `Berlin, Germany` or `Basement, Room 3a`.

`birthDate` → A string in ISO 8601 calendar date format (`YYYY-MM-DD`) indicating the user's date of birth. The earliest representable year is 1900. This field is optional.

`disposition` → A string, one of `intrinsic`, `system`, `dynamic`, `regular`, `container`, `foreign`, `reserved`. If specified clarifies the disposition of the user, i.e. the context it is defined in. For regular, "human" users this should be `regular`, for system users (i.e. users that system services run under, and similar) this should be `system`. The `intrinsic` disposition should be used only for the two users that have special meaning to the OS kernel itself, i.e. the `root` and `nobody` users. The `container` string should be used for users that are used by an OS container, and hence will show up in `ps` listings and such, but are only defined in container context. The `foreign` string should be used for users from UID ranges which are used for OS images from foreign systems, i.e. where local resolution would not make sense. Finally, `reserved` should be used for any users outside of these use-cases. Note that this property is entirely optional and applications are assumed to be able to derive the disposition of a user automatically from a record even in absence of this field, based on other fields, for example the numeric UID. By setting this field explicitly applications can override this default determination.

`lastChangeUSec` → An unsigned 64-bit integer value, referring to a timestamp in µs since the epoch 1970, indicating when the user record (specifically, any of the `regular`, `privileged`, `perMachine` sections) was last changed. This field is used when comparing two records of the same user to identify the newer one, and is used for example for automatic updating of user records, where appropriate.

`lastPasswordChangeUSec` → Similar, also an unsigned 64-bit integer value, indicating the point in time the password (or any authentication token) of the user was last changed. This corresponds to the `sp_lstchg` field of `struct spwd`, i.e. the matching field in the user shadow database `/etc/shadow`, though provides finer resolution.

`shell` → A string, referring to the shell binary to use for terminal logins of this user. This corresponds with the `pw_shell` field of `struct passwd`, and should contain an absolute file system path. For system users not suitable for terminal log-in this field should not be set.

`umask` → The `umask` to set for the user's login sessions. Takes an integer. Note that usually on UNIX the umask is noted in octal, but JSON's integers are generally written in decimal, hence in this context we denote it umask in decimal too. The specified value should be in the valid range for umasks, i.e. 0000…0777 (in octal as typical in UNIX), or 0…511 (in decimal, how it actually appears in the JSON record). This `umask` is automatically set by [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) for all login sessions of the user.

`environment` → An array of strings, each containing an environment variable and its value to set for the user's login session, in a format compatible with [`putenv()`](https://man7.org/linux/man-pages/man3/putenv.3.html). Any environment variable listed here is automatically set by [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) for all login sessions of the user.

`timeZone` → A string indicating a preferred timezone to use for the user. When logging in [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) will automatically initialize the `$TZ` environment variable from this string. The string should be a `tzdata` compatible location string, for example: `Europe/Berlin`.

`preferredLanguage` → A string indicating the preferred language/locale for the user. It is combined with the `additionalLanguages` field to initialize the `$LANG` and `$LANGUAGE` environment variables on login; see below for more details. This string should be in a format compatible with the `$LANG` environment variable, for example: `de_DE.UTF-8`.

`additionalLanguages` → An array of strings indicating the preferred languages/locales that should be used in the event that translations for the `preferredLanguage` are missing, listed in order of descending priority. This allows multi-lingual users to specify all the languages that they know, so software lacking translations in the user's primary language can try another language that the user knows rather than falling back to the default English. All entries in this field must be valid locale names, compatible with the `$LANG` variable, for example: `de_DE.UTF-8`. When logging in [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) will prepend `preferredLanguage` (if set) to this list (if set), remove duplicates, and then automatically initialize the `$LANGUAGE` variable with the resulting list. It will also initialize `$LANG` variable with the first entry in the resulting list.

`niceLevel` → An integer value in the range -20…19. When logging in [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) will automatically initialize the login process' nice level to this value with, which is then inherited by all the user's processes, see [`setpriority()`](https://man7.org/linux/man-pages/man2/setpriority.2.html) for more information.

`resourceLimits` → An object, where each key refers to a Linux resource limit (such as `RLIMIT_NOFILE` and similar). Their values should be an object with two keys `cur` and `max` for the soft and hard resource limit. When logging in [`pam_systemd`](https://www.freedesktop.org/software/systemd/man/latest/pam_systemd.html) will automatically initialize the login process' resource limits to these values, which is then inherited by all the user's processes, see [`setrlimit()`](https://man7.org/linux/man-pages/man2/setrlimit.2.html) for more information.

`locked` → A boolean value. If true, the user account is locked, the user may not log in. If this field is missing it should be assumed to be false, i.e. logins are permitted. This field corresponds to the `sp_expire` field of `struct spwd` (i.e. the `/etc/shadow` data for a user) being set to zero or one.

`notBeforeUSec` → An unsigned 64-bit integer value, indicating a time in µs since the UNIX epoch (1970) before which the record should be considered invalid for the purpose of logging in.

`notAfterUSec` → Similar, but indicates the point in time *after* which logins shall not be permitted anymore. This corresponds to the `sp_expire` field of `struct spwd`, when it is set to a value larger than one, but provides finer granularity.

`storage` → A string, one of `classic`, `luks`, `directory`, `subvolume`, `fscrypt`, `cifs`. Indicates the storage mechanism for the user's home directory. If `classic` the home directory is a plain directory as in classic UNIX. When `directory`, the home directory is a regular directory, but the `~/.identity` file in it contains the user's user record, so that the directory is self-contained. Similar, `subvolume` is a `btrfs` subvolume that also contains a `~/.identity` user record; `fscrypt` is an `fscrypt`-encrypted directory, also containing the `~/.identity` user record; `luks` is a per-user LUKS volume that is mounted as home directory, and `cifs` a home directory mounted from a Windows File Share. The five latter types are primarily used by `systemd-homed` when managing home directories, but may be used if other managers are used too. If this is not set, `classic` is the implied default.

`diskSize` → An unsigned 64-bit integer, indicating the intended home directory disk space in bytes to assign to the user. Depending on the selected storage type this might be implemented differently: for `luks` this is the intended size of the file system and LUKS volume, while for the others this likely translates to classic file system quota settings.

`diskSizeRelative` → Similar to `diskSize` but takes a relative value, but specifies a fraction of the available disk space on the selected storage medium to assign to the user. This unsigned integer value is normalized to 2^32 = 100%.

`skeletonDirectory` → Takes a string with the absolute path to the skeleton directory to populate a new home directory from. This is only used when a home directory is first created, and defaults to `/etc/skel` if not defined.

`accessMode` → Takes an unsigned integer in the range 0…511 indicating the UNIX access mask for the home directory when it is first created.

`tasksMax` → Takes an unsigned 64-bit integer indicating the maximum number of tasks the user may start in parallel during system runtime. This counts all tasks (i.e. threads, where each process is at least one thread) the user starts or that are forked from these processes even if the user identity is changed (for example by setuid binaries/`su`/`sudo` and similar). [`systemd-logind.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-logind.service.html) enforces this by setting the `TasksMax` slice property for the user's slice `user-$UID.slice`.

`memoryHigh`/`memoryMax` → These take unsigned 64-bit integers indicating upper memory limits for all processes of the user (plus all processes forked off them that might have changed user identity), in bytes. Enforced by [`systemd-logind.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-logind.service.html), similar to `tasksMax`.

`cpuWeight`/`ioWeight` → These take unsigned integers in the range 1…10000 (defaults to 100) and configure the CPU and IO scheduling weights for the user's processes as a whole. Also enforced by [`systemd-logind.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-logind.service.html), similar to `tasksMax`, `memoryHigh` and `memoryMax`.

`mountNoDevices`/`mountNoSuid`/`mountNoExecute` → Three booleans that control the `nodev`, `nosuid`, `noexec` mount flags of the user's home directories. Note that these booleans are only honored if the home directory is managed by a subsystem such as `systemd-homed.service` that automatically mounts home directories on login.

`cifsDomain` → A string indicating the Windows File Sharing domain (CIFS) to use. This is generally useful, but particularly when `cifs` is used as storage mechanism for the user's home directory, see above.

`cifsUserName` → A string indicating the Windows File Sharing user name (CIFS) to associate this user record with. This is generally useful, but particularly useful when `cifs` is used as storage mechanism for the user's home directory, see above.

`cifsService` → A string indicating the Windows File Share service (CIFS) to mount as home directory of the user on login. Should be in format `//<host>/<service>/<directory/…>`. The directory part is optional. If missing the top-level directory of the CIFS share is used.

`cifsExtraMountOptions` → A string with additional mount options to pass to `mount.cifs` when mounting the home directory CIFS share.

`imagePath` → A string with an absolute file system path to the file, directory or block device to use for storage backing the home directory. If the `luks` storage is used, this refers to the loopback file or block device node to store the LUKS volume on. For `fscrypt`, `directory`, `subvolume` this refers to the directory to bind mount as home directory on login. Not defined for `classic` or `cifs`.

`homeDirectory` → A string with an absolute file system path to the home directory. This is where the image indicated in `imagePath` is mounted to on login and thus indicates the application facing home directory while the home directory is active, and is what the user's `$HOME` environment variable is set to during log-in. It corresponds to the `pw_dir` field of `struct passwd`.

`uid` → An unsigned integer in the range 0…4294967295: the numeric UNIX user ID (UID) to use for the user. This corresponds to the `pw_uid` field of `struct passwd`.

`gid` → An unsigned integer in the range 0…4294967295: the numeric UNIX group ID (GID) to use for the user. This corresponds to the `pw_gid` field of `struct passwd`.

`memberOf` → An array of strings, each indicating a UNIX group this user shall be a member of. The listed strings must be valid group names, but it is not required that all groups listed exist in all contexts: any entry for which no group exists should be silently ignored.

`fileSystemType` → A string, one of `ext4`, `xfs`, `btrfs` (possibly others) to use as file system for the user's home directory. This is primarily relevant when the storage mechanism used is `luks` as a file system to use inside the LUKS container must be selected.

`partitionUuid` → A string containing a lower-case, text-formatted UUID, referencing the GPT partition UUID the home directory is located in. This is primarily relevant when the storage mechanism used is `luks`.

`luksUuid` → A string containing a lower-case, text-formatted UUID, referencing the LUKS volume UUID the home directory is located in. This is primarily relevant when the storage mechanism used is `luks`.

`fileSystemUuid` → A string containing a lower-case, text-formatted UUID, referencing the file system UUID the home directory is located in. This is primarily relevant when the storage mechanism used is `luks`.

`luksDiscard` → A boolean. If true and `luks` storage is used, controls whether the loopback block devices, LUKS and the file system on top shall be used in `discard` mode, i.e. erased sectors should always be returned to the underlying storage. If false and `luks` storage is used turns this behavior off. In addition, depending on this setting an `FITRIM` or `fallocate()` operation is executed to make sure the image matches the selected option.

`luksOfflineDiscard` → A boolean. Similar to `luksDiscard`, it controls whether to trim/allocate the file system/backing file when deactivating the home directory.

`luksExtraMountOptions` → A string with additional mount options to append to the default mount options for the file system in the LUKS volume.

`luksCipher` → A string, indicating the cipher to use for the LUKS storage mechanism.

`luksCipherMode` → A string, selecting the cipher mode to use for the LUKS storage mechanism.

`luksVolumeKeySize` → An unsigned integer, indicating the volume key length in bytes to use for the LUKS storage mechanism.

`luksPbkdfHashAlgorithm` → A string, selecting the hash algorithm to use for the PBKDF operation for the LUKS storage mechanism.

`luksPbkdfType` → A string, indicating the PBKDF type to use for the LUKS storage mechanism.

`luksPbkdfForceIterations` → An unsigned 64-bit integer, indicating the intended number of iterations for the PBKDF operation, when LUKS storage is used.

`luksPbkdfTimeCostUSec` → An unsigned 64-bit integer, indicating the intended time cost for the PBKDF operation, when the LUKS storage mechanism is used, in µs. Ignored when `luksPbkdfForceIterations` is set.

`luksPbkdfMemoryCost` → An unsigned 64-bit integer, indicating the intended memory cost for the PBKDF operation, when LUKS storage is used, in bytes.

`luksPbkdfParallelThreads` → An unsigned 64-bit integer, indicating the intended required parallel threads for the PBKDF operation, when LUKS storage is used.

`luksSectorSize` → An unsigned 64-bit integer, indicating the sector size to use for the LUKS storage mechanism, in bytes. Must be a power of two between 512 and 4096.

`autoResizeMode` → A string, one of `off`, `grow`, `shrink-and-grow`. Unless set to `off`, controls whether the home area shall be grown automatically to the size configured in `diskSize` automatically at login time. If set to `shrink-and-grown` the home area is also shrunk to the minimal size possible (as dictated by used disk space and file system constraints) on logout.

`rebalanceWeight` → An unsigned integer, `null` or a boolean. Configures the free disk space rebalancing weight for the home area. The integer must be in the range 1…10000 to configure an explicit weight. If unset, or set to `null` or `true` the default weight of 100 is implied. If set to 0 or `false` rebalancing is turned off for this home area.

`service` → A string declaring the service that defines or manages this user record. It is recommended to use reverse domain name notation for this. For example, if `systemd-homed` manages a user a string of `io.systemd.Home` is used for this.

`rateLimitIntervalUSec` → An unsigned 64-bit integer that configures the authentication rate limiting enforced on the user account. This specifies a timer interval (in µs) within which to count authentication attempts. When the counter goes above the value configured in `rateLimitBurst` log-ins are temporarily refused until the interval passes.

`rateLimitBurst` → An unsigned 64-bit integer, closely related to `rateLimitIntervalUSec`, that puts a limit on authentication attempts within the configured time interval.

`enforcePasswordPolicy` → A boolean. Configures whether to enforce the system's password policy when creating the home directory for the user or changing the user's password. By default the policy is enforced, but if this field is false it is bypassed.

`autoLogin` → A boolean. If true the user record is marked as suitable for auto-login. Systems are supposed to automatically log in a user marked this way during boot, if there's exactly one user on it defined this way.

`preferredSessionType` → A string that indicates the user's preferred session type (i.e. `x11`, `wayland`, or other values valid for `$XDG_SESSION_TYPE`). This should be used by the display manager to pre-select the correct environment to log into.

`preferredSessionLauncher` → A string that indicates the user's preferred session launcher desktop entry file (i.e. `gnome`, `gnome-classic`, `plasma`, `kodi`, or others that appear in `/usr/share/xsessions/` or `/usr/share/wayland-sessions/`). This should be used by the display manager to pre-select the correct environment to launch when the user logs in.

`stopDelayUSec` → An unsigned 64-bit integer, indicating the time in µs the per-user service manager is kept around after the user fully logged out. This value is honored by [`systemd-logind.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-logind.service.html). If set to zero the per-user service manager is immediately terminated when the user logs out, and longer values optimize high-frequency log-ins as the necessary work to set up and tear down a log-in is reduced if the service manager stays running.

`killProcesses` → A boolean. If true all processes of the user are automatically killed when the user logs out. This is enforced by [`systemd-logind.service`](https://www.freedesktop.org/software/systemd/man/latest/systemd-logind.service.html). If false any processes left around when the user logs out are left running.

`passwordChangeMinUSec`/`passwordChangeMaxUSec` → An unsigned 64-bit integer, encoding how much time has to pass at least/at most between password changes of the user. This corresponds with the `sp_min` and `sp_max` fields of `struct spwd` (i.e. the `/etc/shadow` entries of the user), but offers finer granularity.

`passwordChangeWarnUSec` → An unsigned 64-bit integer, encoding how much time to warn the user before their password expires, in µs. This corresponds with the `sp_warn` field of `struct spwd`.

`passwordChangeInactiveUSec` → An unsigned 64-bit integer, encoding how much time has to pass after the password expired that the account is deactivated. This corresponds with the `sp_inact` field of `struct spwd`.

`passwordChangeNow` → A boolean. If true the user has to change their password on next login. This corresponds with the `sp_lstchg` field of `struct spwd` being set to zero.

`pkcs11TokenUri` → An array of strings, each with an RFC 7512 compliant PKCS#11 URI referring to security token (or smart card) of some form, that shall be associated with the user and may be used for authentication. The URI is used to search for an X.509 certificate and associated private key that may be used to decrypt an encrypted secret key that is used to unlock the user's account (see below). It's undefined how precise the URI is: during log-in it is tested against all plugged in security tokens and if there's exactly one matching private key found with it it is used.

`fido2HmacCredential` → An array of strings,each with a Base64-encoded FIDO2 credential ID that shall be used for authentication with FIDO2 devices that implement the `hmac-secret` extension. The salt to pass to the FIDO2 device is found in `fido2HmacSalt`.

`recoveryKeyType` → An array of strings, each indicating the type of one recovery key. The only supported recovery key type at the moment is `modhex64`, for details see the description of `recoveryKey` below. An account may have any number of recovery keys defined, and the array should have one entry for each.

`selfModifiableFields` → An array of strings, each corresponding to a field name that can appear in the `regular` or `perMachine` sections. The user may be allowed to edit any field in this list without authenticating as an administrator. Note that the user will only be allowed to edit fields in `perMachine` sections that match the machine the user is performing the edit from.

`selfModifiableBlobs` → Similar to `selfModifiableFields`, but it lists blobs that the user is allowed to edit.

`selfModifiablePrivileged` → Similar to `selfModifiableFields`, but it lists fields in the `privileged` section that the user is allowed to edit.

`tmpLimit` → A numeric value encoding a disk quota limit in bytes enforced on `/tmp/` on login, in case it is backed by volatile file system (such as `tmpfs`).

`tmpLimitScale` → Similar, but encodes a relative value, normalized to `UINT32_MAX` as 100%. This value is applied relative to the file system size. If both `tmpLimit` and `tmpLimitScale` are set, the lower of the two should be enforced. If neither field is set the implementation might apply a default limit.

`devShmLimit`, `devShmLimitScale` → Similar to the previous two, but apply to `/dev/shm/` rather than `/tmp/`.

`defaultArea` → The default home directory "area" to enter after logging in. Areas are named subdirectories below `~/Areas/` of the user, and can be used to maintain separate secondary home directories within the primary home directory of the user. Typically, a home directory "area" can be specified at login time, but if that's not done, and `defaultArea` is set, this area is selected. The value must be a string that qualifies as a valid filename. After login, the `$HOME` environment variable will point to `~/Areas/` of the user, suffixed by the selected area name, and `$XDG_AREA` will be set to the area string (unprefixed).

`privileged` → An object, which contains the fields of the `privileged` section of the user record, see below.

`perMachine` → An array of objects, which contain the `perMachine` section of the user record, and thus fields to apply on specific systems only, see below.

`binding` → An object, keyed by machine IDs formatted as strings, pointing to objects that contain the `binding` section of the user record, i.e. additional fields that bind the user record to a specific machine, see below.

`status` → An object, keyed by machine IDs formatted as strings, pointing to objects that contain the `status` section of the user record, i.e. additional runtime fields that expose the current status of the user record on a specific system, see below.

`signature` → An array of objects, which contain cryptographic signatures of the user record, i.e. the fields of the `signature` section of the user record, see below.

`secret` → An object, which contains the fields of the `secret` section of the user record, see below.

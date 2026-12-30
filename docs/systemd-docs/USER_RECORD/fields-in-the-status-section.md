---
title: "JSON User Records: Fields in the status section"
source: "systemd-docs"
url: "https://systemd.io/USER_RECORD/#fields-in-the-status-section"
license: "LGPL-2.1-or-later"
category: "Users, Groups and Home Directories"
part_of: "USER_RECORD.md"
---

# JSON User Records: Fields in the status section

As mentioned, the `status` section contains additional fields about the user record that are exclusively acquired during runtime, and that expose runtime metrics of the user and similar metadata that shall not be persisted but are only acquired "on-the-fly" when requested.

This section is arranged similarly to the `binding` section: the `status` sub-object of the top-level user record object is keyed by the machine ID, which points to the object with the fields defined here. The following fields are defined:

`aliases` → An array of strings, each being a valid UNIX user name. This is similar to the top-level field of the same name. The purpose of this field is to allow user record providers to dynamically insert additional alias names into the user record, depending on the precise query. This is useful to implement case-insensitive user names (or support for similar non-normalized user record naming), as it allows the provider to insert the precise casing/spelling of the user name used for the look-up in the record data, without this being part of the persisted record. Note that clients doing a look-up typically re-validate user records against the lookup keys they provided, hence it's essential that any dynamic alias name appears in the user record, without this being part of the persistent part of the record.

`diskUsage` → An unsigned 64-bit integer. The currently used disk space of the home directory in bytes. This value might be determined in different ways, depending on the selected storage mechanism. For LUKS storage this is the file size of the loopback file or block device size. For the directory/subvolume/fscrypt storage this is the current disk space used as reported by the file system quota subsystem.

`diskFree` → An unsigned 64-bit integer, denoting the number of "free" bytes in the disk space allotment, i.e. usually the difference between the disk size as reported by `diskSize` and the used already as reported in `diskFree`, but possibly skewed by metadata sizes, disk compression and similar.

`diskSize` → An unsigned 64-bit integer, denoting the disk space currently allotted to the user, in bytes. Depending on the storage mechanism this can mean different things (see above). In contrast to the top-level field of the same (or the one in the `perMachine` section), this field reports the current size allotted to the user, not the intended one. The values may differ when user records are updated without the home directory being re-sized.

`diskCeiling`/`diskFloor` → Unsigned 64-bit integers indicating upper and lower bounds when changing the `diskSize` value, in bytes. These values are typically derived from the underlying data storage, and indicate in which range the home directory may be re-sized in, i.e. in which sensible range the `diskSize` value should be kept.

`state` → A string indicating the current state of the home directory. The precise set of values exposed here are up to the service managing the home directory to define (i.e. are up to the service identified with the `service` field below). However, it is recommended to stick to a basic vocabulary here: `inactive` for a home directory currently not mounted, `absent` for a home directory that cannot be mounted currently because it does not exist on the local system, `active` for a home directory that is currently mounted and accessible.

`service` → A string identifying the service that manages this user record. For example `systemd-homed.service` sets this to `io.systemd.Home` to all user records it manages. This is particularly relevant to define clearly the context in which `state` lives, see above. Note that this field also exists on the top-level object (i.e. in the `regular` section), which it overrides. The `regular` field should be used if conceptually the user record can only be managed by the specified service, and this `status` field if it can conceptually be managed by different managers, but currently is managed by the specified one.

`signedLocally` → A boolean. If true indicates that the user record is signed by a public key for which the private key is available locally. This means that the user record may be modified locally as it can be re-signed with the private key. If false indicates that the user record is signed by a public key recognized by the local manager but whose private key is not available locally. This means the user record cannot be modified locally as it couldn't be signed afterwards.

`goodAuthenticationCounter` → An unsigned 64-bit integer. This counter is increased by one on every successful authentication attempt, i.e. an authentication attempt where a security token of some form was presented and it was correct.

`badAuthenticationCounter` → An unsigned 64-bit integer. This counter is increased by one on every unsuccessfully authentication attempt, i.e. an authentication attempt where a security token of some form was presented and it was incorrect.

`lastGoodAuthenticationUSec` → An unsigned 64-bit integer, indicating the time of the last successful authentication attempt in µs since the UNIX epoch (1970).

`lastBadAuthenticationUSec` → Similar, but the timestamp of the last unsuccessfully authentication attempt.

`rateLimitBeginUSec` → An unsigned 64-bit integer: the µs timestamp since the UNIX epoch (1970) where the most recent rate limiting interval has been started, as configured with `rateLimitIntervalUSec`.

`rateLimitCount` → An unsigned 64-bit integer, counting the authentication attempts in the current rate limiting interval, see above. If this counter grows beyond the value configured in `rateLimitBurst` authentication attempts are temporarily refused.

`removable` → A boolean value. If true the manager of this user record determined the home directory being on removable media. If false it was determined the home directory is in internal built-in media. (This is used by `systemd-logind.service` to automatically pick the right default value for `stopDelayUSec` if the field is not explicitly specified: for home directories on removable media the delay is selected very low to minimize the chance the home directory remains in unclean state if the storage device is removed from the system by the user).

`accessMode` → The access mode currently in effect for the home directory itself.

`fileSystemType` → The file system type backing the home directory: a short string, such as "btrfs", "ext4", "xfs".

`fallbackShell`, `fallbackHomeDirectory` → These fields have the same contents and format as the `shell` and `homeDirectory` fields (see above). When the `useFallback` field (see below) is set to true, the data from these fields should override the fields of the same name without the `fallback` prefix.

`useFallback` → A boolean that allows choosing between the regular `shell` and `homeDirectory` fields or the fallback fields of the same name (see above). If `true` the fallback fields should be used in place of the regular fields, if `false` or unset the regular fields should be used. This mechanism is used for enable subsystems such as SSH to allow logins into user accounts, whose homed directories need further unlocking (because the SSH native authentication cannot release a suitabable disk encryption key), which the fallback shell provides.

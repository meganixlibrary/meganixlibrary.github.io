---
title: "homectl(1): Commands"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Commands"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Commands

The following commands are understood:

## `list`

List all home directories (along with brief details) currently managed by `systemd-homed.service`. This command is also executed if none is specified on the command line. (Note that the list of users shown by this command does not include users managed by other subsystems, such as system users or any traditional users listed in `/etc/passwd`.)

Added in version 245.

## `activate USER [USER…]`

Activate one or more home directories. The home directories of each listed user will be activated and made available under their mount points (typically in `/home/$USER`). Note that any home activated this way stays active indefinitely, until it is explicitly deactivated again (with `deactivate`, see below), or the user logs in and out again and it thus is deactivated due to the automatic deactivation-on-logout logic.

Activation of a home directory involves various operations that depend on the selected storage mechanism. If the LUKS2 mechanism is used, this generally involves: inquiring the user for a password, setting up a loopback device, validating and activating the LUKS2 volume, checking the file system, mounting the file system, and potentially changing the ownership of all included files to the correct UID/GID.

Added in version 245.

## `deactivate USER [USER…]`

Deactivate one or more home directories. This undoes the effect of `activate`.

Added in version 245.

## `inspect USER [USER…]`

Show various details about the specified home directories. This shows various information about the home directory and its user account, including runtime data such as current state, disk use and similar. Combine with `--json=` to show the detailed JSON user record instead, possibly combined with `--export-format=` to suppress certain aspects of the output.

Added in version 245.

## `authenticate USER [USER…]`

Validate authentication credentials of a home directory. This queries the caller for a password (or similar) and checks that it correctly unlocks the home directory. This leaves the home directory in the state it is in, i.e. it leaves the home directory in inactive state if it was inactive before, and in active state if it was active before.

Added in version 245.

## `create USER`, `create --identity=PATH [USER]`

Create a new home directory/user account of the specified name. Use the various user record property options (as documented above) to control various aspects of the home directory and its user accounts.

The specified user name should follow the strict syntax described on [User/Group Name Syntax](https://systemd.io/USER_NAMES).

Added in version 245.

## `adopt PATH [PATH…]`

Adopts one or more existing home directories on the local system. Takes one or more paths to `*.home` LUKS home directories or `*.homedir/` standalone home directories or subvolumes previously created by `systemd-homed` and makes them available locally for login. The referenced files are not moved. This is an alternative for moving such home directories into `/home/` (where they would be picked up automatically).

Added in version 258.

## `register FILE [FILE…]`

Registers one or more users, without creating their home directories. Takes one or more paths to JSON user record files. If the path is specified as `-` reads the JSON user record from standard input.

Registering a user makes it accessible on the local system without creating a new home directory. This is particularly useful for making a user accessible on a system it was not originally created on.

Here's an example how to make a local user account with its home directory accessible on a remote system, using SMB/CIFS file sharing. With Samba installed in its default configuration invoke as `root`:

```
# smbpasswd -a lennart
```

Continue as regular user `lennart`:

```
$ homectl update lennart --ssh-authorized-keys=… -N --storage=cifs --cifs-service="//$HOSTNAME/lennart"
$ homectl get-signing-key | ssh targetsystem homectl add-signing-key --key-name="$HOSTNAME".public
$ homectl inspect -E lennart | ssh targetsystem homectl register -
$ ssh lennart@targetsystem
```

This first ensures the user account `lennart` is known to and accessible by Samba. It then registers a local SSH access that shall be used for accessing this user, and configures CIFS as default storage for non-local systems on the account. It then adds the local system's account signing key to the target system. Then it registers the local user account with the target system. Finally it logs into the account on the target system. The target system will then connect back via SMB/CIFS to access the home directory.

Added in version 258.

## `unregister USER…`

Unregisters one or more user accounts. This only removes the user record from the local system, it does not delete the home directory. The home directory can be readded via the `register` or `adopt` command later, on this or another system. Note that unregistering a user whose home directory is placed in `/home/` will not make the user disappear from the local user database, as all supported home directories placed there will show up in the user database. However, the user record will become "unfixated", i.e. lose its binding to the local system. When logged into it will automatically regain the binding, and acquire a local UID/GID pair.

Added in version 258.

## `remove USER`

Remove a home directory/user account. This will remove both the home directory's user record and the home directory itself, and thus delete all files and directories owned by the user.

Added in version 245.

## `update USER`, `update --identity=PATH [USER]`

Update a home directory/user account. Use the various user record property options (as documented above) to make changes to the account, or alternatively provide a full, updated JSON user record via the `--identity=` option.

Note that changes to user records not signed by a cryptographic private key available locally are not permitted, unless `--identity=` is used with a user record that is already correctly signed by a recognized private key.

Added in version 245.

## `passwd USER`

Change the password of the specified home directory/user account.

Added in version 245.

## `resize USER BYTES`

Change the disk space assigned to the specified home directory. If the LUKS2 storage mechanism is used this will automatically resize the loopback file and the file system contained within. Note that if `ext4` is used inside of the LUKS2 volume, it is necessary to deactivate the home directory before shrinking it (i.e the user has to log out). Growing can be done while the home directory is active. If `xfs` is used inside of the LUKS2 volume the home directory may not be shrunk whatsoever. On all three of `ext4`, `xfs` and `btrfs` the home directory may be grown while the user is logged in, and on the latter also shrunk while the user is logged in. If the `subvolume`, `directory`, `fscrypt` storage mechanisms are used, resizing will change file system quota. The size parameter may make use of the usual suffixes B, K, M, G, T (to the base of 1024). The special strings `min` and `max` may be specified in place of a numeric size value, for minimizing or maximizing disk space assigned to the home area, taking constraints of the file system, disk usage inside the home area and on the backing storage into account.

Added in version 245.

## `lock USER`

Temporarily suspend access to the user's home directory and remove any associated cryptographic keys from memory. Any attempts to access the user's home directory will stall until the home directory is unlocked again (i.e. re-authenticated). This functionality is primarily intended to be used during system suspend to make sure the user's data cannot be accessed until the user re-authenticates on resume. This operation is only defined for home directories that use the LUKS2 storage mechanism.

Added in version 245.

## `unlock USER`

Resume access to the user's home directory again, undoing the effect of `lock` above. This requires authentication of the user, as the cryptographic keys required for access to the home directory need to be reacquired.

Added in version 245.

## `lock-all`

Execute the `lock` command on all suitable home directories at once. This operation is generally executed on system suspend (i.e. by `systemctl suspend` and related commands), to ensure all active user's cryptographic keys for accessing their home directories are removed from memory.

Added in version 245.

## `deactivate-all`

Execute the `deactivate` command on all active home directories at once. This operation is generally executed on system shut down (i.e. by `systemctl poweroff` and related commands), to ensure all active user's home directories are fully deactivated before `/home/` and related file systems are unmounted.

Added in version 247.

## `with USER COMMAND…`

Activate the specified user's home directory, run the specified command (under the caller's identity, not the specified user's) and deactivate the home directory afterwards again (unless the user is logged in otherwise). This command is useful for running privileged backup scripts and such, but requires authentication with the user's credentials in order to be able to unlock the user's home directory.

Added in version 245.

## `rebalance`

Rebalance free disk space between active home areas and the backing storage. See `--rebalance-weight=` above. This executes no operation unless there's at least one active LUKS2 home area that has disk space rebalancing enabled. This operation is synchronous: it will only complete once disk space is rebalanced according to the rebalancing weights. Note that rebalancing also takes place automatically in the background in regular intervals. Use this command to synchronously ensure disk space is properly redistributed before initiating an operation requiring large amounts of disk space.

Added in version 250.

## `firstboot`

This command is supposed to be invoked during the initial boot of the system. It checks whether any regular home area exists so far, and if not queries the user interactively on the console for user name and password and creates one (only if `--prompt-new-user` is specified). Alternatively, if one or more service credentials whose name starts with `home.create.` are passed to the command (containing a user record in JSON format) these users are automatically created at boot.

This command is invoked by the `systemd-homed-firstboot.service` service unit.

Added in version 256.

## `list-signing-keys`

Show a list of public keys that home directories can be signed with to be allowed for local login. One such key (`local.public`) will be generated automatically for signing locally created home directories, but additional public keys may be registered to accept home directories from other origins too (see `add-signing-key` below).

Added in version 258.

## `get-signing-key [NAME…]`

Write the public key identified by the specified name to standard output (in PEM format). If no name is specified defaults to `local.public`, i.e. the automatically generated key for locally created home directories.

Added in version 258.

## `add-signing-key [FILE…]`

Add public key(s) from the specified PEM key file(s) to the list of keys that home areas have to be signed by to be permitted for local login. If a path of `-` is specified, or if no file is specified at all, the key will be read from standard input. The key file name(s) must carry the `.public` suffix, and the file name(s) will be used to name the key(s) once added, too. If a key is added from standard input the key name must be specified explicitly via `--key-name=`, see above.

This command is useful for permitting local home directories to be used on a remote system. Example:

```
homectl get-signing-key | ssh myotherhost homectl add-signing-key --key-name="$HOSTNAME".public
```

Added in version 258.

## `remove-signing-key NAME…`

Remove the public key identified by the specified name from the list of keys that control from which origins to permit home directories for login.

Added in version 258.

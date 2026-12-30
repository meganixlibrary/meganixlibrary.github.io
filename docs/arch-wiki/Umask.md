---
title: "umask"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Umask"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Commands"]
revision: 880627
updated: "2026-07-02"
---

# umask

**Related articles**

- [File permissions and attributes](File_permissions_and_attributes.md)

The [umask](https://en.wikipedia.org/wiki/umask) utility is used to control the file-creation mode mask, which determines the initial value of file permission bits for newly created files. The behaviour of this utility is standardized by [POSIX](https://en.wikipedia.org/wiki/POSIX) and described in the [POSIX Programmer's Manual](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/umask.html). Because *umask* affects the current shell execution environment, it is usually implemented as built-in command of a shell.

## Meaning of the mode mask

The mode mask contains the permission bits that should **not** be set on a newly created file, hence it is the [logical complement](https://en.wikipedia.org/wiki/Logical_complement) of the permission bits set on a newly created file. If some bit in the mask is set to `1`, the corresponding permission for the newly created file will be disabled. Hence the mask acts as a filter to strip away permission bits and helps with setting default access to files.

The resulting value for permission bits to be set on a newly created file is calculated using bitwise [material nonimplication](https://en.wikipedia.org/wiki/Material_nonimplication) (also known as abjunction), which can be expressed in logical notation:

```
R: (D & (~M))
```

That is, the resulting permissions `R` are the result of [bitwise conjunction](https://en.wikipedia.org/wiki/Logical_conjunction) of default permissions `D` and the [bitwise negation](https://en.wikipedia.org/wiki/Bitwise_negation) of file-creation mode mask `M`.

> **Note:**
> - The default creation permissions are `777` for directories.
> - Since Linux does not allow a file to be created with execution permissions, the default creation permissions are only `666` for files.
> - Only the file permission bits of the mask are used under Linux - see [umask(2)](https://man.archlinux.org/man/umask.2). The *suid*, *sgid* and *sticky* bits of the mask are ignored.

For example, let us assume that the file-creation mode mask is `027`. Here the bitwise representation of each digit represents:

- `0` stands for the *user* permission bits not set on a newly created file
- `2` stands for the *group* permission bits not set on a newly created file
- `7` stands for the *other* permission bits not set on a newly created file

With the information provided by the table below this means that for a newly created file, for example owned by `User1` user and `Group1` group, `User1` has all the possible permissions (octal value `7`) for the newly created file, other users of the `Group1` group do not have write permissions (octal value `5`), and any other user does not have any permissions (octal value `0`) to the newly created file. So with the `027` mask taken for this example, files will be created with `750` permissions.

****

| Octal | Binary | Meaning |
|---|---|---|
| `0` | `000` | no permissions |
| `1` | `001` | execute only |
| `2` | `010` | write only |
| `3` | `011` | write and execute |
| `4` | `100` | read only |
| `5` | `101` | read and execute |
| `6` | `110` | read and write |
| `7` | `111` | read, write and execute |

## Display the current mask value

To display the current mask, simply invoke `umask` without specifying any arguments. The default output style depends on implementation, but it is usually octal:

`$ umask`
```
0027
```

When the `-S` option, standardized by POSIX, is used, the mask will be displayed using symbolic notation. However, the **symbolic notation value will always be the logical complement of the octal value**, i.e. the permission bits to be set on the newly created file:

`$ umask -S`
```
u=rwx,g=rx,o=
```

## Set the mask value

> **Note:** Umask values can be set on a case-by-case basis. For example, desktop users may find the restricted permissions on their home folder sufficient (`useradd -m` creates the directory with `700` permission by default), as they make all files within inaccessible to other users. Should this not be practical (for example when using [Apache HTTP Server](Apache_HTTP_Server.md)), and public files are stored amongst private ones, then consider restricting the umask instead and be aware of [Sudo#Permissive umask](Sudo.md#permissive-umask).

You can set the umask value through the *umask* command. The string specifying the mode mask follows the same syntactic rules as the mode argument of [chmod](File_permissions_and_attributes.md#changing-permissions) (see the [POSIX Programmer's Manual](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/chmod.html#tag_20_17_13) for details).

The system-wide umask value is set in `/etc/login.defs`. It may also be set in the default shell [configuration files](Command-line_shell.md#configuration-files) (e.g. `/etc/bash.bashrc`). Most Linux distributions, [including Arch](https://gitlab.archlinux.org/archlinux/packaging/packages/shadow/-/blob/main/0003-Add-Arch-Linux-defaults-for-login.defs.patch), set a umask default value of `022` at `/etc/login.defs`. One can also set the umask via the [PAM](PAM.md) `pam_umask.so` module, which takes precedence over the system-wide setting but may be overridden by user configuration.

If you need to set a different value, you can either directly edit such file, thus affecting all users, or call `umask` from your shell's user configuration file, e.g. `~/.bashrc` to only change your umask setting, however these changes will only take effect after the next login. To change the umask during your current session only, simply run *umask* with the needed value. For example, executing `umask 077` will give you read and write permissions for new files, and read, write and execute permissions for new folders.

As mentioned by [pam_umask(8) § DESCRIPTION](https://man.archlinux.org/man/pam_umask.8#DESCRIPTION), `umask=value` can also be used in the `/etc/passwd` section of the [Users and groups#User database](Users_and_groups.md#user-database). See the discussion about [setting UMASK in GECOS field](https://bbs.archlinux.org/viewtopic.php?pid=1857211#p1857211)

To check what umask is being used by your user's services/programs run:

```
$ ps -u $USER -o pid= | xargs -I % sh -c 'echo PID=%, $(grep '^Umask:' "/proc/%/status"), Process=$(ps -w -p % -o cmd=)'
```

### Set umask value for KDE / Plasma

Setting the umask value via `/etc/login.defs` does no longer work for KDE / Plasma sessions because these are started as systemd [user units](Systemd/User.md).

The umask value can be set via `pam_umask.so` or a systemd [drop-in file](Systemd.md#drop-in-files).

#### systemd

`/etc/systemd/system/user@.service.d/override.conf`
```
[Service]
UMask=0002
```

After applying the above, if you do not see services/programs in your user session picking up the new umask value, then you can drop the same file into `~/.config/systemd/user/service.d/` and it will be applied to all services in your user session. [\[1\]](https://wiki.debian.org/Permissions#Per-user_umask_settings)

#### pam_umask

Using `pam_umask.so` allows to set the system-wide umask value for both, text console and graphical KDE sessions in one single place. Any changes in `/etc/login.defs` or systemd configuration can be omitted. Therefore, `pam_umask.so` needs to be enabled in a configuration file that is included by both, `/etc/pam.d/login` and for [#systemd](Umask.md#systemd).

Ensure the following line is present:

`/etc/pam.d/system-login`
```
session    optional   pam_umask.so         umask=022
```

### Site-specific

[Edit](Help/Reading.md#append-add-create-edit) `/etc/login.defs` and update the `UMASK` value. For example:

`/etc/login.defs`
```
UMASK 077
```

## See also

- POSIX Programmer's Manual:
  - [umask](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/umask.html) (also available as [umask(1p)](https://man.archlinux.org/man/umask.1p))
  - [chmod (extended description)](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/chmod.html#tag_20_17_13) (also available as [chmod(1p)](https://man.archlinux.org/man/chmod.1p))
- [027 umask: a compromise between security and simplicity](https://blogs.gentoo.org/mgorny/2011/10/18/027-umask-a-compromise-between-security-and-simplicity/)

---
title: "homectl(1): General User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#General%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): General User Record Properties

The following options control various properties of the user records/home directories that `systemd-homed.service` manages. These switches may be used in conjunction with the `create` and `update` commands for configuring various aspects of the home directory and the user account:

## `--real-name=NAME`, `-c NAME`

The real name for the user. This corresponds with the GECOS field on classic UNIX NSS records.

Added in version 245.

## `--realm=REALM`

The realm for the user. The realm associates a user with a specific organization or installation, and allows distinguishing users of the same name defined in different contexts. The realm can be any string that also qualifies as valid DNS domain name, and it is recommended to use the organization's or installation's domain name for this purpose, but this is not enforced nor required. On each system only a single user of the same name may exist, and if a user with the same name and realm is seen it is assumed to refer to the same user while a user with the same name but different realm is considered a different user. Note that this means that two users sharing the same name but with distinct realms are not allowed on the same system. Assigning a realm to a user is optional.

Added in version 245.

## `--alias=NAME[,NAME…]`

Additional names for the user. Takes one or more valid UNIX user names, separated by commas. May be used multiple times to define multiple aliases. An alias username may be specified wherever the primary user name may be specified, and resolves to the same user record.

Added in version 258.

## `--email-address=EMAIL`

Takes an electronic mail address to associate with the user. On log-in the `$EMAIL` environment variable is initialized from this value.

Added in version 245.

## `--location=TEXT`

Takes location specification for this user. This is free-form text, which might or might not be usable by geo-location applications. Example: `--location="Berlin, Germany"` or `--location="Basement, Room 3a"`

Added in version 245.

## `--birth-date=[DATE]`

Takes a birth date for the user in ISO 8601 calendar date format (`YYYY-MM-DD`). The earliest representable year is 1900. If an empty string is passed the birth date is reset to unset.

Added in version 261.

## `--icon-name=ICON`

Takes an icon name to associate with the user, following the scheme defined by the [Icon Naming Specification](https://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).

Added in version 245.

## `--home-dir=PATH`, `-dPATH`

Takes a path to use as home directory for the user. Note that this is the directory the user's home directory is mounted to while the user is logged in. This is not where the user's data is actually stored, see `--image-path=` for that. If not specified, defaults to `/home/$USER`.

Added in version 245.

## `--uid=UID`

Takes a preferred numeric UNIX UID to assign this user. If a user is to be created with the specified UID and it is already taken by a different user on the local system then creation of the home directory is refused. Note though, if after creating the home directory it is used on a different system and the configured UID is taken by another user there, then `systemd-homed` may assign the user a different UID on that system. The specified UID must be outside of the system user range. It is recommended to use the 60001…60513 UID range for this purpose. If not specified, the UID is automatically picked. If the home directory is found to be owned by a different UID when logging in, the home directory and everything underneath it will have its ownership changed automatically before login completes.

Note that changing this option for existing home directories generally has no effect on home directories that already have been registered locally (have a local *binding*), as the UID used for an account on the local system is determined when the home directory is first activated on it, and then remains in effect until the home directory is removed.

Note that users managed by `systemd-homed` always have a matching group associated with the same name as well as a GID matching the UID of the user. Thus, configuring the GID separately is not permitted.

Added in version 245.

## `--member-of=GROUP`, `-G GROUP`

Takes a comma-separated list of auxiliary UNIX groups this user shall belong to. Example: `--member-of=wheel` to provide the user with administrator privileges. Note that `systemd-homed` does not manage any groups besides a group matching the user in name and numeric UID/GID. Thus any groups listed here must be registered independently, for example with [groupadd(8)](https://man7.org/linux/man-pages/man8/groupadd.8.html). Any non-existent groups are ignored. This option may be used more than once, in which case all specified group lists are combined. If the user is currently a member of a group which is not listed, the user will be removed from the group.

Added in version 245.

## `--capability-bounding-set=CAPABILITIES`, `--capability-ambient-set=CAPABILITIES`

These options take a space separated list of process capabilities (e.g. `CAP_WAKE_ALARM`, `CAP_BLOCK_SUSPEND`, …) that shall be set in the capability bounding and ambient sets for all the user's sessions. See [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html) for details on the capabilities concept. These options may be used more than once, in which case the specified lists are combined. If the parameter begins with a `~` character the effect is inverted: the specified capability is dropped from the specific set.

Added in version 254.

## `--access-mode=MODE`

Takes a UNIX file access mode written in octal. Configures the access mode of the home directory itself. Note that this is only used when the directory is first created, and the user may change this any time afterwards. Example: `--access-mode=0700`

Added in version 245.

## `--umask=MASK`

Takes the access mode mask (in octal syntax) to apply to newly created files and directories of the user ("umask"). If set this controls the initial umask set for all login sessions of the user, possibly overriding the system's defaults.

Added in version 245.

## `--skel=PATH`

Takes a file system path to a directory. Specifies the skeleton directory to initialize the home directory with. All files and directories in the specified path are copied into any newly create home directory. If not specified, defaults to `/etc/skel/`.

Added in version 245.

## `--shell=SHELL`

Takes a file system path. Specifies the shell binary to execute on terminal logins. If not specified, defaults to `/bin/bash`.

Added in version 245.

## `--setenv=VARIABLE[=VALUE]`

Takes an environment variable assignment to set for all user processes. May be used multiple times to set multiple environment variables. When `=` and *`VALUE`* are omitted, the value of the variable with the same name in the program environment will be used.

Note that a number of other settings also result in environment variables to be set for the user, including `--email=`, `--timezone=` and `--language=`.

Added in version 245.

## `--timezone=TIMEZONE`

Takes a time zone location name that sets the timezone for the specified user. When the user logs in the `$TZ` environment variable is initialized from this setting. Example: `--timezone=Europe/Amsterdam` will result in the environment variable `TZ=:Europe/Amsterdam`. (`:` is used intentionally as part of the timezone specification, see [tzset(3)](https://man7.org/linux/man-pages/man3/tzset.3.html).)

Added in version 245.

## `--language=LANG`

Takes a comma- or colon-separated list of languages preferred by the user, ordered by descending priority. The `$LANG` and `$LANGUAGE` environment variables are initialized from this value on login, and thus values suitable for these environment variables are accepted here, for example `--language=de_DE.UTF-8`. This option may be used more than once, in which case the language lists are concatenated.

Added in version 245.

## `--default-area=AREA`

Takes a string identifying a home directory "area" to use as default. Areas are secondary home directories within the primary home directory of a user. When logging in a user can specify the area they wish to log into, which ensures that the `$HOME` environment variable is set to `~/Areas/` suffixed by the area name.

For details on the area concept see [pam_systemd_home(8)](../pam_systemd_home.8.md). Note that this option just defines the default, which can be overridden at login time.

When this option is specified with an empty string as value any previously declared default area is removed from the user record.

Added in version 258.

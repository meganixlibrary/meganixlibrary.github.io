---
title: "su"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Su"
license: "GFDL-1.3-or-later"
categories: ["Security", "Commands"]
revision: 887043
updated: "2026-10-07"
---

# su

**Related articles**

- [Users and groups](Users_and_groups.md)
- [sudo](Sudo.md)
- [run0](Systemd/run0.md)
- [List of applications/Security#Privilege elevation](List_of_applications/Security.md#privilege-elevation)

The [su](https://en.wikipedia.org/wiki/Su_%28Unix%29) [core utility](Core_utilities.md) (substitute user) is used to assume the identity of another user on the system, root by default.

See [PAM](PAM.md) for ways to configure *su'*s behavior.

## Installation

*su* is part of the [util-linux](https://archlinux.org/packages/?name=util-linux) package.

> **Tip:** [sudo-rs](https://archlinux.org/packages/?name=sudo-rs) has [su-rs(1)](https://man.archlinux.org/man/su-rs.1), an alternative memory-safe implementation of *su*.

## Usage

To assume the login of another user, pass the username that you want to become to *su*, as in:

```
$ su username
```

By default, when running as a regular user, you will be prompted for the password of the user you are attempting to become. When running *su* as root, no password is required.

If no username is passed, *su* assumes the root user, and the password for which you are prompted will be that of root.

For more information, see [su(1)](https://man.archlinux.org/man/su.1).

## Tips and tricks

### Login shell

The default behavior of *su* is to remain within the current directory and to maintain the environment variables of the original user (rather than switch to those of the new user).

Note the following important contrasting considerations:

- It sometimes can be advantageous for a system administrator to use the shell account of an ordinary user rather than its own. In particular, occasionally the most efficient way to solve a user's problem is to log into that user's account in order to reproduce or debug the problem.
- However, in many situations it is not desirable, or it can even be dangerous, for the root user to be operating from an ordinary user's shell account and with that account's environment variables rather than from its own. While inadvertently using an ordinary user's shell account, root could install a program or make other changes to the system that would not have the same result as if they were made while using the root account. For instance, a program could be installed that could give the ordinary user power to accidentally damage the system or gain unauthorized access to certain data.

Thus, it is advisable that administrative users, as well as any other users that are authorized to use *su* (and it is suggested that there be very few, if any) acquire the habit of always running the *su* command with the `-l`/`--login` option. It has two effects:

1. Switches from the current directory to the home directory of the new user (e.g., to `/root` in the case of the root user) by *logging in* as that user.
2. Changes the environment variables to those of the new user, as dictated by their shell [runtime configuration file](Command-line_shell.md#configuration-files). That is, the current directory and environment will be changed to what would be expected if the new user had actually logged on to a new session (rather than just taking over an existing session).

Thus, administrators should generally use *su* as follows:

```
$ su -l
```

An identical result is produced by adding the username root:

```
$ su -l root
```

Likewise, the same can be done for any other user (e.g. for a user named archie):

```
# su -l archie
```

To log into a passwordless user, first log in as root and then log into the passwordless user account from the root shell:

```
$ su -l
# runuser -l archie
```

> **Note:** There is no need to use *su* when already privileged. *runuser* in such cases is a better choice that avoids another layer of [setuid](Security/storage.md#suid-and-sgid-files) process. For details, refer to [su(1)](https://man.archlinux.org/man/su.1).

> **Tip:**
> - You will sometimes encounter *su* being used to get a login shell with `su -`, rather than `su -l`/`su --login`. This shorthand is discouraged because the `-` option can encounter parsing limitations, see [su(1) § DESCRIPTION](https://man.archlinux.org/man/su.1#DESCRIPTION).
> - You may wish to add an alias for this:
>   ```
>   alias su="su -l"
>   ```

### su and wheel

BSD *su* allows only members of the `wheel` [user group](Users_and_groups.md#group-management) to assume root's identity by default. This is not the default behavior of GNU *su*, but this behavior can be mimicked using [PAM](PAM.md). Uncomment the appropriate line in `/etc/pam.d/su` and `/etc/pam.d/su-l`:

```
auth required pam_wheel.so use_uid
```

### Nologin users

You cannot run commands as an other user by simply using `su user -c command` if they are not allowed to login (i.e. they have `/bin/false` or `/usr/bin/nologin` [set as their shell](Users_and_groups.md#user-management)).

You can work around this by specifying the shell to use:

```
# su -s /usr/bin/bash nologin_user
```

---
title: "systemd/run0"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Systemd/run0"
license: "GFDL-1.3-or-later"
aliases: ["Run0"]
categories: ["Security", "Commands"]
revision: 888909
updated: "2026-10-28"
---

# systemd/run0

**Related articles**

- [Users and groups](../Users_and_groups.md)
- [sudo](../Sudo.md)
- [doas](../Doas.md)

[run0(1)](https://man.archlinux.org/man/run0.1) is a privilege elevation tool. It is implemented as an alternative invocation mode of [systemd-run(1)](https://man.archlinux.org/man/systemd-run.1). run0 provides a safer and more robust alternative to the [sudo](../Sudo.md) mechanism, without relying on [suid](../Security/storage.md#suid-and-sgid-files) binaries. It uses [polkit](../Polkit.md) for authentication.

## Installation

*run0* is installed with [systemd](../Systemd.md).

[Install](../Help/Reading.md#installation-of-packages) [polkit](https://archlinux.org/packages/?name=polkit), as it is required to handle authorization.

## Configuration

*run0* does not have a configuration file. Configuration is done with [Polkit#Actions](../Polkit.md#actions) and [Polkit#Authorization rules](../Polkit.md#authorization-rules).

Default [Polkit#Administrator identities](../Polkit.md#administrator-identities) grants group `wheel` the `addAdminRule`, therefore consider to add your user to the [wheel](../Users_and_groups.md#user-groups) group to authenticate as your own user.

### Authentication caching

*sudo*-like authentication can be cached for a short period by the `ExpirationSeconds` setting in [polkitd.conf(5)](https://man.archlinux.org/man/polkitd.conf.5) (by default 5 minutes). Unlike *sudo*, invoking *run0* again does not reset the expiration countdown. Allowing *run0* to be cached requires installing the following *polkit* rule:

`/etc/polkit-1/rules.d/90-run0-password-caching.rules`
```
/* Allow authentication caching for run0 */
polkit.addRule(function(action, subject) {
    if (action.id == "org.freedesktop.systemd1.manage-units") {
        return polkit.Result.AUTH_ADMIN_KEEP;
    }
});
```

## Usage

To use *run0*, simply prefix a command and its arguments with `run0` and a space:

```
$ run0 cmd
```

For example, to use pacman:

```
$ run0 pacman -Syu
```

To launch an interactive shell (similar to `sudo -i` or `su -l`), just type `run0`.

With the `--empower` option, privileged commands are run as the current user, avoiding a full root context. This is useful to run a command with privileges but still have all created files and directories be owned by your current user.

Options for `systemd-run` also apply. See [systemd-run(1)](https://man.archlinux.org/man/systemd-run.1) and [run0(1)](https://man.archlinux.org/man/run0.1).

> **Tip:** See [Security#SUID-free](../Security/storage.md#suid-free) for an advanced usage example.

## See also

- [run0 announcement on Mastodon](https://mastodon.social/@pid_eins/112353324518585654)
- [polkit authentication caching support](https://github.com/polkit-org/polkit/commit/7d44d62a02f090a5a71c4ca10d58c7c2b54881eb)
- [polkitd: add support for INI config file and use it for auth expiration timer](https://github.com/polkit-org/polkit/pull/604/changes)

---
title: "Security: Restricting root"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Restricting_root"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Restricting root

The root user is, by definition, the most powerful user on a system. It is also difficult to [audit](../Audit_framework.md) the root user account. It is therefore important to restrict usage of the root user account as much as possible. There are a number of ways to keep the power of the root user while limiting its ability to cause harm.

## Use sudo instead of su

Using [sudo](../Sudo.md) for privileged access is preferable to [su](../Su.md) for a number of reasons:

- It keeps a log of which normal privilege user has run each privileged command.
- The root user password need not be given out to each user who requires root access.
- `sudo` prevents users from accidentally running commands as *root* that do not need root access, because a full root terminal is not created. This aligns with the [principle of least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege).
- Individual programs may be enabled per user, instead of offering complete root access just to run one command.

See [Sudo#Configuration](../Sudo.md#configuration).

### Editing files using sudo

See [Sudo#Editing files](../Sudo.md#editing-files). Alternatively, you can use editors like `rvim` or `rnano` which have restricted capabilities in order to be safe to run as root.

## Restricting root login

Once [sudo](../Sudo.md) is properly configured, full root access can be heavily restricted or denied without losing much usability. To disable root, but still allowing to use [sudo](../Sudo.md), you can use [passwd(1)](https://man.archlinux.org/man/passwd.1) with `passwd --lock root`.

### Allow only certain users

The [PAM](../PAM.md) `pam_wheel.so` lets you allow only users in the group `wheel` to login using [su](../Su.md). See [su#su and wheel](../Su.md#su-and-wheel).

### Denying SSH login

Even if you do not wish to deny root login for local users, it is always good practice to [deny root login via SSH](../OpenSSH/server-usage.md#deny). The purpose of this is to add an additional layer of security before a user can completely compromise your system remotely.

### Specify acceptable login combinations with access.conf

> **Warning:** If you are using GNOME 49 or later, you should make sure the group *gdm* can log in locally. This can be done with a `+:(gdm):LOCAL` rule. [\[13\]](https://gitlab.gnome.org/GNOME/gdm/-/issues/1021)

When someone attempts to log in with [PAM](../PAM.md), `/etc/security/access.conf` is checked for the first combination that matches their login properties. Their attempt then fails or succeeds based on the rule for that combination.

```
+:root:LOCAL
-:root:ALL
```

Rules can be set for specific groups and users. In this example, the user archie is allowed to login locally, as are all users in the wheel and adm groups. All other logins are rejected:

```
+:archie:LOCAL
+:(wheel):LOCAL
+:(adm):LOCAL
-:ALL:ALL
```

Read more at [access.conf(5)](https://man.archlinux.org/man/access.conf.5)

---
title: "Security: User setup"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#User_setup"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: User setup

## Do not use the root account for daily use

Following the principle of least privilege, do not use the root user for daily use. Create a non-privileged user account for each person using the system. See [List of applications/Security#Privilege elevation](../List_of_applications/Security.md#privilege-elevation) for ways of temporarily gaining privileged access.

## Enforce a delay after a failed login attempt

Add the following line to `/etc/pam.d/system-login` to add a delay of at least 4 seconds between failed login attempts:

`/etc/pam.d/system-login`
```
auth optional pam_faildelay.so delay=4000000
```

> **Note:** This line needs to be the first line in the file.

`4000000` is the time in microseconds to delay.

Other PAM modules besides `pam_faildelay` can also suggest such a delay; if multiple modules do so, PAM will use the longest one.

In particular, both `pam_unix` and `pam_faillock` set a minimum delay of 2 seconds by default. In order to completely remove this delay, you need to add the `nodelay` parameter to any `auth` lines of these modules, for example

`/etc/pam.d/system-auth`
```
auth       [success=1 default=bad]     pam_unix.so          try_first_pass nullok nodelay
```

## Lock out user after three failed login attempts

Since [pambase](https://archlinux.org/packages/?name=pambase) 20200721.1-2, `pam_faillock.so` is enabled by default to lock out users for 10 minutes after 3 failed login attempts in a 15 minute period (see [FS#67644](https://bugs.archlinux.org/task/67644)). The lockout only applies to password authentication (e.g. login and *sudo*), public key authentication over SSH is still accepted. To prevent complete denial-of-service, this lockout is disabled for the root user by default.

To unlock a user, do:

```
$ faillock --user username --reset
```

By default, the lock mechanism is a file per-user located at `/run/faillock/`. Deleting or emptying the file unlocks that user—the directory is owned by root, but the file is owned by the user, so the `faillock` command only empties the file, therefore does not require root.

The module `pam_faillock.so` can be configured with the file `/etc/security/faillock.conf`. The lockout parameters:

- `unlock_time` — the lockout time (in seconds, default 10 minutes).
- `fail_interval` — the time in which failed logins can cause a lockout (in seconds, default 15 minutes).
- `deny` — the number of failed logins before lockout (default 3).

> **Tip:** The primary purpose for the lockout is to slow down brute-force attacks so that they become infeasible. Hence, if lockouts due to mistyping of passwords become too frequent, relaxing the number of attempts may be preferred to reducing the lockout time.

> **Note:** `deny = 0` will disable the lockout mechanism entirely.

By default, all user locks are lost after reboot. If your attacker can reboot the machine, it is more secure if locks persist. To make locks persist, change the `dir` parameter in `/etc/security/faillock.conf` to `/var/lib/faillock`.

No restart is required for changes to take effect. See [faillock.conf(5)](https://man.archlinux.org/man/faillock.conf.5) for further configuration options, such as enabling lockout for the root account, disabling for centralized login (e.g. LDAP), etc.

> **Note:** If you make locks persistent, following the changes introduced in polkit 127: you may have to relax the sandbox of its helper agent in order to keep it functional. The best way is to create a drop-in for its systemd unit via `systemctl edit polkit-agent-helper\@.service` and add:
> ```
> [Service]
> ReadWritePaths=/var/lib/faillock
> ```

## Limit amount of processes

On systems with many, or untrusted users, it is important to limit the number of processes each can run at once, therefore preventing [fork bombs](https://en.wikipedia.org/wiki/Fork_bomb) and other denial of service attacks. The `/etc/security/limits.conf` configuration determines how many processes each user, or group can have open, and is empty (except for useful comments) by default. Adding the following lines to this file will limit all users to 100 active processes, unless they use the `prlimit` command to explicitly raise their maximum to 200 for that session. These values can be changed according to the appropriate number of processes a user should have running, or the hardware of the box you are administrating.

```
* soft nproc 100
* hard nproc 200
```

The current number of threads for each user can be found with `ps --no-headers -Leo user | sort | uniq --count`. This may help with determining appropriate values for the users' limits; see also [limits.conf](../Limits.conf.md).

## Display server

Prefer using [Wayland](../Wayland.md) over [Xorg](../Xorg.md) as [Display server](../List_of_applications/Other/display-servers.md). Xorg's design predates modern security practices and is [considered insecure](https://security.stackexchange.com/questions/4641/why-are-people-saying-that-the-x-window-system-is-not-secure/4646#4646) by many. For example, Xorg applications may record keystrokes while inactive.

For Xorg applications within Wayland, the Xwayland compatibility layer will automatically use rootless Xorg. If you must run [Xorg](../Xorg.md), it is always recommended to [avoid running it as root](../Xorg.md#rootless-xorg) and to [make sure it does not listen on abstract and TCP sockets](../Xorg.md#sockets).

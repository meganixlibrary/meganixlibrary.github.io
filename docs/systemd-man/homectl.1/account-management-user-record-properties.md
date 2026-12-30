---
title: "homectl(1): Account Management User Record Properties"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/homectl.html#Account%20Management%20User%20Record%20Properties"
license: "LGPL-2.1-or-later"
summary: "Create, remove, change or inspect home directories"
part_of: "homectl.1.md"
---

# homectl(1): Account Management User Record Properties

## `--locked=BOOLEAN`

Takes a boolean argument. Specifies whether this user account shall be locked. If true logins into this account are prohibited, if false (the default) they are permitted (of course, only if authorization otherwise succeeds).

Added in version 245.

## `--not-before=TIMESTAMP`, `--not-after=TIMESTAMP`

These options take a timestamp string, in the format documented in [systemd.time(7)](../systemd.time.7.md) and configures points in time before and after logins into this account are not permitted.

Added in version 245.

## `--rate-limit-interval=SECS`, `--rate-limit-burst=NUMBER`

Configures a rate limit on authentication attempts for this user. If the user attempts to authenticate more often than the specified number, on a specific system, within the specified time interval authentication is refused until the time interval passes. Defaults to 10 times per 1min.

Added in version 245.

## `--password-hint=TEXT`

Takes a password hint to store alongside the user record. This string is stored accessible only to privileged users and the user itself and may not be queried by other users. Example: `--password-hint="My first pet's name"`.

Added in version 245.

## `--enforce-password-policy=BOOL`, `-P`

Takes a boolean argument. Configures whether to enforce the system's password policy for this user, regarding quality and strength of selected passwords. Defaults to on. `-P` is short for `--enforce-password-policy=no`.

Added in version 245.

## `--password-change-now=BOOL`

Takes a boolean argument. If true the user is asked to change their password on next login.

Added in version 245.

## `--password-change-min=TIME`, `--password-change-max=TIME`, `--password-change-warn=TIME`, `--password-change-inactive=TIME`

Each of these options takes a time span specification as argument (in the syntax documented in [systemd.time(7)](../systemd.time.7.md)) and configures various aspects of the user's password expiration policy. Specifically, `--password-change-min=` configures how much time has to pass after changing the password of the user until the password may be changed again. If the user tries to change their password before this time passes the attempt is refused. `--password-change-max=` configures how soon after it has been changed the password expires and needs to be changed again. After this time passes logging in may only proceed after the password is changed. `--password-change-warn=` specifies how much earlier than then the time configured with `--password-change-max=` the user is warned at login to change their password as it will expire soon. Finally, `--password-change-inactive=` configures the time which has to pass after the password as expired until the user is not permitted to log in or change the password anymore. Note that these options only apply to password authentication, and do not apply to other forms of authentication, for example PKCS#11-based security token authentication.

Added in version 245.

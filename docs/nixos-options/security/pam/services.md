---
title: "security.pam.services"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.pam.services"
license: "MIT"
options: 72
part_of: "security/pam.md"
---

# security.pam.services

## `security.pam.services`

This option defines the PAM services. A service typically corresponds to a program that uses PAM, e.g. `login` or `passwd`. Each attribute of this set defines a PAM service, with the attribute name defining the name of the service.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.enable`

Whether to enable this PAM service.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.enableAppArmor`

Enable support for attaching AppArmor profiles at the user/group level, e.g., as part of a role based access control scheme.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.enableGnomeKeyring`

If enabled, pam_gnome_keyring will attempt to automatically unlock the user's default Gnome keyring upon login. If the user login password does not match their keyring password, Gnome Keyring will prompt separately after login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.enableUMask`

If enabled, the pam_umask module will be loaded.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.enableUMask
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.allowNullPassword`

Whether to allow logging into accounts that have no password set (i.e., have an empty password field in `/etc/passwd` or `/etc/group`). This does not enable logging into disabled accounts (i.e., that have the password field set to `!`). Note that regardless of what the pam_unix documentation says, accounts with hashed empty passwords are always allowed to log in.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.duoSecurity.enable`

If set, use the Duo Security pam module `pam_duo` for authentication. Requires configuration of `security.duosec` options.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.failDelay.enable`

If enabled, this will replace the `FAIL_DELAY` setting from `login.defs`. Change the delay on failure per-application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.failDelay.delay`

The delay time (in microseconds) on failure.

**Type:** `signed integer`

**Default:**

```nix
3000000
```

**Example:**

```nix
1000000
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.forwardXAuth`

Whether X authentication keys should be passed from the calling user to the target user (e.g. for `su`)

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.fprintAuth`

If set, fingerprint reader will be used (if exists and your fingerprints are enrolled).

> **Note:** This setting should only be enabled for clients that can ensure user attention, such as lockscreens. See https://github.com/NixOS/nixpkgs/issues/442117

**Type:** `boolean`

**Default:**

```nix
config.services.fprintd.enablePam
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.gnupg.enable`

If enabled, pam_gnupg will attempt to automatically unlock the user's GPG keys with the login password via `gpg-agent`. The keygrips of all keys to be unlocked should be written to `~/.pam-gnupg`, and can be queried with `gpg -K --with-keygrip`. Presetting passphrases must be enabled by adding `allow-preset-passphrase` in `~/.gnupg/gpg-agent.conf`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.gnupg.noAutostart`

Don't start `gpg-agent` if it is not running. Useful in conjunction with starting `gpg-agent` as a systemd user service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.gnupg.storeOnly`

Don't send the password immediately after login, but store for PAM `session`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.googleAuthenticator.enable`

If set, users with enabled Google Authenticator (created `~/.google_authenticator`) will be required to provide Google Authenticator token to log in.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.googleAuthenticator.allowNullOTP`

Whether to allow login for accounts that have no OTP set (i.e., accounts with no OTP configured or no existing `~/.google_authenticator`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.googleAuthenticator.forwardPass`

The authentication provides a single field requiring the user's password followed by the one-time password (OTP).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.googleOsLoginAccountVerification`

If set, will use the Google OS Login PAM modules (`pam_oslogin_login`, `pam_oslogin_admin`) to verify possible OS Login users and set sudoers configuration accordingly. This only makes sense to enable for the `sshd` PAM service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.googleOsLoginAuthentication`

If set, will use the `pam_oslogin_login`'s user authentication methods to authenticate users using 2FA. This only makes sense to enable for the `sshd` PAM service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.howdy.enable`

Whether to enable the Howdy PAM module.

If set, users can be authenticated using Howdy, the Windows Hello™-style facial authentication service.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.howdy.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.howdy.control`

This option sets the PAM "control" used for this module.

**Type:** `string`

**Default:**

```nix
config.security.pam.howdy.control
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.kwallet.enable`

If enabled, pam_wallet will attempt to automatically unlock the user's default KDE wallet upon login. If the user has no wallet named "kdewallet", or the login password does not match their wallet password, KDE will prompt separately after login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.kwallet.package`

The kwallet-pam package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.kwallet-pam
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.kwallet.forceRun`

The `force_run` option is used to tell the PAM module for KWallet to forcefully run even if no graphical session (such as a GUI display manager) is detected. This is useful for when you are starting an X Session or a Wayland Session from a TTY. If you intend to log-in from a TTY, it is recommended that you enable this option **and** ensure that `plasma-kwallet-pam.service` is started by `graphical-session.target`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.lastlog.enable`

Whether to update `/var/log/wtmp`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.lastlog.silent`

Whether to suppress the message showing the last login date.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.limits`

Attribute set describing resource limits. Defaults to the value of [`security.pam.loginLimits`](../pam.md#securitypamloginlimits). The meaning of the values is explained in `limits.conf(5)`.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.limits.*.domain`

Username, groupname, or wildcard this limit applies to

**Type:** `string`

**Example:**

```nix
"@wheel"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.limits.*.item`

Item this limit applies to

**Type:** `one of "core", "data", "fsize", "memlock", "nofile", "rss", "stack", "cpu", "nproc", "as", "maxlogins", "maxsyslogins", "priority", "locks", "sigpending", "msgqueue", "nice", "rtprio"`

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.limits.*.type`

Type of this limit

**Type:** `one of "-", "hard", "soft"`

**Default:**

```nix
"-"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.limits.*.value`

Value of this limit

**Type:** `string or signed integer`

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.logFailures`

Whether to log authentication failures in `/var/log/faillog`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.makeHomeDir`

Whether to try to create home directories for users with `$HOME`s pointing to nonexistent locations on session login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.mysqlAuth`

If set, the `pam_mysql` module will be used to authenticate users against a MySQL/MariaDB database.

**Type:** `boolean`

**Default:**

```nix
config.users.mysql.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.name`

Name of the PAM service.

**Type:** `string`

**Example:**

```nix
"sshd"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.nodelay`

Whether the delay after typing a wrong password should be disabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.oathAuth`

If set, the OATH Toolkit will be used.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.oath.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.oo7.enable`

Whether to enable automatically unlock the user's default Session Keyring using pam_oo7. If the user's login password does not match their keyring password, oo7 will prompt separately after login. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.otpwAuth`

If set, the OTPW system will be used (if `~/.otpw` exists).

**Type:** `boolean`

**Default:**

```nix
config.security.pam.enableOTPW
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.p11Auth`

If set, keys listed in `~/.ssh/authorized_keys` and `~/.eid/authorized_certificates` can be used to log in with the associated PKCS#11 tokens.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.p11.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.pamMount`

Enable PAM mount (pam_mount) system to mount filesystems on user login.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.mount.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.requireWheel`

Whether to permit root access only to members of group wheel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.rootOK`

If set, root doesn't need to authenticate (e.g. for the `useradd` service).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.rosec.enable`

If enabled, pam_rosec will attempt to automatically unlock the user's rosec vault upon login. If the user login password does not match their vault password, rosec will prompt separately after login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.rssh`

If set, the calling user's SSH agent is used to authenticate against the configured keys. This module works in a manner similar to pam_ssh_agent_auth, but supports a wider range of SSH key types, including those protected by security keys (FIDO2).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.setEnvironment`

Whether the service should set the environment variables listed in [`environment.sessionVariables`](../../environment.md#environmentsessionvariables) using `pam_env.so`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.setLoginUid`

Set the login uid of the process (`/proc/self/loginuid`) for auditing purposes. The login uid is only set by ‘entry points’ like `login` and `sshd`, not by commands like `sudo`.

**Type:** `boolean`

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.showMotd`

Whether to show the message of the day.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.enable`

If set, ONLY prevents users from logging into nodes if they have no jobs in the node. This module is a legacy implementation with functionality limited to login restrictions.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.enable`

If set, it prevents users from logging into nodes if they have no jobs in the node. It also tracks any other spawned processes for accounting and ensures complete job cleanup when a job is completed for any successful connection. Spawned processes get "adopted" as external steps into the current job. As such, those steps get integrated with Slurm accounting and control group facilities.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings`

Slurm Adopt Settings. More information is available at:

- https://slurm.schedmd.com/pam_slurm_adopt.html

**Type:** `open submodule of attribute set of (null or boolean or string or signed integer or path in the Nix store)`

**Default:**

```nix
{
  service = "‹name›";
}
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings.action_adopt_failure`

What to do if the process is unable to be adopted into a job. `allow` matches the upstream default which is only really suitable for testing; production systems will want `deny` as a default.

**Type:** `one of "allow", "deny"`

**Default:**

```nix
"deny"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings.action_generic_failure`

Catch all for failures related to kernel issues or slurmd access. Ignore falls through to the next PAM module, allowing the connection to go through without adoption.

**Type:** `one of "ignore", "allow", "deny"`

**Default:**

```nix
"ignore"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings.action_no_jobs`

What to do if no jobs from the user are found, deny or ignore (pass along to next PAM module).

**Type:** `one of "ignore", "deny"`

**Default:**

```nix
"deny"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings.action_unknown`

If the user has jobs, attach them to the newest job. Allow the connection through without adoption.

**Type:** `one of "newest", "allow", "deny"`

**Default:**

```nix
"newest"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings.disable_x11`

Disable or enable x11 sessions. '0' means the adopted connection has Slurm X11 forwarding with DISPLAY overwritten using X11 tunnel endpoint details.

**Type:** `one of "0", "1"`

**Default:**

```nix
"0"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings.join_container`

Attach to a container created by job_container/tmpfs

**Type:** `one of "true", "false"`

**Default:**

```nix
"true"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.slurm.adopt.settings.nodename`

Set this only when the Slurm `NodeName` for this machine differs from `hostname -s`. If unset, `pam_slurm_adopt` uses the host short name.

**Type:** `null or non-empty string`

**Default:**

```nix
null
```

**Example:**

```nix
"compute-a-01"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.sshAgentAuth`

If set, the calling user's SSH agent is used to authenticate against the keys in the calling user's `~/.ssh/authorized_keys`. This is useful for `sudo` on password-less remote systems.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.sssdStrictAccess`

enforce sssd access control

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.startSession`

If set, the service will register a new session with systemd's login manager. For local sessions, this will give the user access to audio devices, CD-ROM drives. In the default PolicyKit configuration, it also allows the user to reboot the system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.text`

Contents of the PAM service file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.ttyAudit.enable`

Enable or disable TTY auditing for specified users

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.ttyAudit.enablePattern`

For each user matching one of comma-separated glob patterns, enable TTY auditing

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.ttyAudit.disablePattern`

For each user matching one of comma-separated glob patterns, disable TTY auditing

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.ttyAudit.openOnly`

Set the TTY audit flag when opening the session, but do not restore it when closing the session. Using this option is necessary for some services that don't fork() to run the authenticated session, such as sudo.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.u2f.enable`

If set, users listed in `$XDG_CONFIG_HOME/Yubico/u2f_keys` (or `$HOME/.config/Yubico/u2f_keys` if XDG variable is not set) are able to log in with the associated U2F key. Path can be changed using `security.pam.u2f.authFile` option.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.u2f.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.u2f.control`

This option sets pam "control". If you want to have multi factor authentication, use "required". If you want to use U2F device instead of regular password, use "sufficient".

Read `pam.conf(5)` for better understanding of this option.

**Type:** `one of "required", "requisite", "sufficient", "optional"`

**Default:**

```nix
config.security.pam.u2f.control
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.unixAuth`

Whether users can log in with passwords defined in `/etc/shadow`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.usshAuth`

If set, users with an SSH certificate containing an authorized principal in their SSH agent are able to log in. Specific options are controlled using the `security.pam.ussh` options.

Note that the [`security.pam.ussh.enable`](../pam.md#securitypamusshenable) must also be set for this option to take effect.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.yubicoAuth`

If set, users listed in `~/.yubico/authorized_yubikeys` are able to log in with the associated Yubikey tokens.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.yubico.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.services.<name>.zfs`

Enable unlocking and mounting of encrypted ZFS home dataset at login.

**Type:** `boolean`

**Default:**

```nix
config.security.pam.zfs.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

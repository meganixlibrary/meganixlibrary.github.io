---
title: "security.pam"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.pam"
license: "MIT"
options: 69
---

# security.pam

**Parts of this page:**

- [security.pam.services](pam/services.md): 72 options

## `security.pam.enable`

Whether to enable PAM, or entirely disable it.

Unless you're building a container image, you probably don't want to disable PAM.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.enableFscrypt`

Whether to enable fscrypt, to automatically unlock directories with the user's login password.

This also enables a service at security.pam.services.fscrypt which is used by fscrypt to verify the user's password when setting up a new protector. If you use something other than pam_unix to verify user passwords, please remember to adjust this PAM service .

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

## `security.pam.enableLegacySettings`

Alternative implementations of pam_unix may not support all legacy arguments. This option will disable all known legacy settings.

> **Note:** Setting this option to false will omit arguments, such as `yescrypt`. Doing so is only safe if the defaults used by pam_unix are sensible.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.enableOTPW`

Whether to enable the OTPW (one-time password) PAM module.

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

## `security.pam.enableUMask`

Whether to enable the umask PAM module.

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

## `security.pam.package`

The pam package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pam
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.dp9ik.enable`

Whether to enable the dp9ik pam module provided by tlsclient.

If set, users can be authenticated against the 9front authentication server given in [`security.pam.dp9ik.authserver`](#securitypamdp9ikauthserver) .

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

## `security.pam.dp9ik.authserver`

This controls the hostname for the 9front authentication server that users will be authenticated against.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.dp9ik.control`

This option sets the pam "control" used for this module.

**Type:** `string`

**Default:**

```nix
"sufficient"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.howdy.enable`

Whether to enable the Howdy PAM module.

If set, users can be authenticated using Howdy, the Windows Hello™-style facial authentication service.

**Type:** `boolean`

**Default:**

```nix
config.services.howdy.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.howdy.control`

This option sets the PAM "control" used for this module.

**Type:** `string`

**Default:**

```nix
config.services.howdy.control
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.krb5.enable`

Enables Kerberos PAM modules (`pam-krb5`, `pam-ccreds`).

If set, users can authenticate with their Kerberos password. This requires a valid Kerberos configuration (`security.krb5.enable` should be set to `true`).

Note that the Kerberos PAM modules are not necessary when using SSS to handle Kerberos authentication.

**Type:** `boolean`

**Default:**

```nix
config.security.krb5.enable
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.loginLimits`

Define resource limits that should apply to users or groups. Each item in the list should be an attribute set with a `domain`, `type`, `item`, and `value` attribute. The syntax and semantics of these attributes must be that described in `limits.conf(5)`.

Note that these limits do not apply to systemd services, whose limits can be changed via [`systemd.settings.Manager`](../systemd/settings.md#systemdsettingsmanager) instead.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    domain = "ftp";
    item = "nproc";
    type = "hard";
    value = "0";
  }
  {
    domain = "@student";
    item = "maxlogins";
    type = "-";
    value = "4";
  }
]
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.loginLimits.*.domain`

Username, groupname, or wildcard this limit applies to

**Type:** `string`

**Example:**

```nix
"@wheel"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.loginLimits.*.item`

Item this limit applies to

**Type:** `one of "core", "data", "fsize", "memlock", "nofile", "rss", "stack", "cpu", "nproc", "as", "maxlogins", "maxsyslogins", "priority", "locks", "sigpending", "msgqueue", "nice", "rtprio"`

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.loginLimits.*.type`

Type of this limit

**Type:** `one of "-", "hard", "soft"`

**Default:**

```nix
"-"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.loginLimits.*.value`

Value of this limit

**Type:** `string or signed integer`

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.makeHomeDir.skelDirectory`

Path to skeleton directory whose contents are copied to home directories newly created by `pam_mkhomedir`.

**Type:** `string`

**Default:**

```nix
"/var/empty"
```

**Example:**

```nix
"/etc/skel"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.makeHomeDir.umask`

The user file mode creation mask to use on home directories newly created by `pam_mkhomedir`.

**Type:** `string`

**Default:**

```nix
"0077"
```

**Example:**

```nix
"0022"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.mount.enable`

Enable PAM mount system to mount filesystems on user login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.additionalSearchPaths`

Additional programs to include in the search path of pam_mount. Useful for example if you want to use some FUSE filesystems like bindfs.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.bindfs ]
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.createMountPoints`

Create mountpoints for volumes if they do not exist.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.cryptMountOptions`

Global mount options that apply to every crypt volume. You can define volume-specific options in the volume definitions.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "allow_discard" ]
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.debugLevel`

Sets the Debug-Level. 0 disables debugging, 1 enables pam_mount tracing, and 2 additionally enables tracing in mount.crypt. The default is 0. For more information, visit <https://pam-mount.sourceforge.net/pam_mount.conf.5.html>.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Example:**

```nix
1
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.extraVolumes`

List of volume definitions for pam_mount. For more information, visit <https://pam-mount.sourceforge.net/pam_mount.conf.5.html>.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.fuseMountOptions`

Global mount options that apply to every FUSE volume. You can define volume-specific options in the volume definitions.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ "nodev" "nosuid" "force-user=%(USER)" "gid=%(USERGID)" "perms=0700" "chmod-deny" "chown-deny" "chgrp-deny" ]
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.logoutHup`

Kill remaining processes after logout by sending a SIGHUP.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.logoutKill`

Kill remaining processes after logout by sending a SIGKILL.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.logoutTerm`

Kill remaining processes after logout by sending a SIGTERM.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.logoutWait`

Amount of microseconds to wait until killing remaining processes after final logout. For more information, visit <https://pam-mount.sourceforge.net/pam_mount.conf.5.html>.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.mount.removeCreatedMountPoints`

Remove mountpoints created by pam_mount after logout. This only affects mountpoints that have been created by pam_mount in the same session.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/security/pam_mount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam_mount.nix)

## `security.pam.oath.enable`

Enable the OATH (one-time password) PAM module.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/oath.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/oath.nix)

## `security.pam.oath.digits`

Specify the lib.length of the one-time password in number of digits.

**Type:** `one of 6, 7, 8`

**Default:**

```nix
6
```

**Declared in:** [nixos/modules/security/oath.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/oath.nix)

## `security.pam.oath.usersFile`

Set the path to file where the user's credentials are stored. This file must not be world readable!

**Type:** `absolute path`

**Default:**

```nix
"/etc/users.oath"
```

**Declared in:** [nixos/modules/security/oath.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/oath.nix)

## `security.pam.oath.window`

Specify the number of one-time passwords to check in order to accommodate for situations where the system and the client are slightly out of sync (iteration for HOTP or time steps for TOTP).

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [nixos/modules/security/oath.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/oath.nix)

## `security.pam.p11.enable`

Enables P11 PAM (`pam_p11`) module.

If set, users can log in with SSH keys and PKCS#11 tokens.

More information can be found [here](https://github.com/OpenSC/pam_p11).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.p11.control`

This option sets pam "control". If you want to have multi factor authentication, use "required". If you want to use the PKCS#11 device instead of the regular password, use "sufficient".

Read `pam.conf(5)` for better understanding of this option.

**Type:** `one of "required", "requisite", "sufficient", "optional"`

**Default:**

```nix
"sufficient"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.rssh.enable`

Whether to enable authenticating using a signature performed by the ssh-agent.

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

## `security.pam.rssh.settings`

Options to pass to the pam_rssh module. Refer to <https://github.com/z4yx/pam_rssh/blob/main/README.md#optional-arguments> for supported values.

Boolean values render just the key if true, and nothing if false. Null values are ignored. All other values are rendered as key-value pairs.

**Type:** `open submodule of attribute set of (null or boolean or string or signed integer or path in the Nix store)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.rssh.settings.auth_key_file`

Path to file with trusted public keys in OpenSSH's `authorized_keys` format. The following variables are expanded to the respective PAM items:

- `service`: `PAM_SERVICE`, the service name,
- `user`: `PAM_USER`, the username of the entity under whose identity service will be given,
- `tty`: `PAM_TTY`, the terminal name,
- `rhost`: `PAM_RHOST`, the requesting hostname, and
- `ruser`: `PAM_RUSER`, the requesting entity.

These PAM items are explained in `pam_get_item(3)`.

Variables may be specified as `$var`, `${var}` or `${var:defaultValue}`.

> **Note:** Specifying user-writeable files here results in an insecure configuration: a malicious process can then edit such an `authorized_keys` file and bypass the ssh-agent-based authentication.
>
> This option is ignored if `security.pam.rssh.settings.authorized_keys_command` is set.
>
> If both this option and `security.pam.rssh.settings.authorized_keys_command` are unset, the keys will be read from `${HOME}/.ssh/authorized_keys`, which should be considered insecure.

**Type:** `null or non-empty string`

**Default:**

```nix
"/etc/ssh/authorized_keys.d/$ruser"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.sshAgentAuth.enable`

Whether to enable authenticating using a signature performed by the ssh-agent. This allows using SSH keys exclusively, instead of passwords, for instance on remote machines .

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

## `security.pam.sshAgentAuth.authorizedKeysFiles`

A list of paths to files in OpenSSH's `authorized_keys` format, containing the keys that will be trusted by the `pam_ssh_agent_auth` module.

The following patterns are expanded when interpreting the path:

- `%f` and `%H` respectively expand to the fully-qualified and short hostname ;
- `%u` expands to the username ;
- `~` or `%h` expands to the user's home directory.

> **Note:** Specifying user-writeable files here result in an insecure configuration: a malicious process can then edit such an authorized_keys file and bypass the ssh-agent-based authentication.
>
> See [issue #31611](https://github.com/NixOS/nixpkgs/issues/31611)

**Type:** `list of string`

**Default:**

```nix
[
  "/etc/ssh/authorized_keys.d/%u"
]
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.enable`

Enables U2F PAM (`pam-u2f`) module.

If set, users listed in `$XDG_CONFIG_HOME/Yubico/u2f_keys` (or `$HOME/.config/Yubico/u2f_keys` if XDG variable is not set) are able to log in with the associated U2F key. The path can be changed using `security.pam.u2f.authFile` option.

File format is:

```
<username1>:<KeyHandle1>,<UserKey1>,<CoseType1>,<Options1>:<KeyHandle2>,<UserKey2>,<CoseType2>,<Options2>:...
<username2>:<KeyHandle1>,<UserKey1>,<CoseType1>,<Options1>:<KeyHandle2>,<UserKey2>,<CoseType2>,<Options2>:...
```

This file can be generated using `pamu2fcfg` command.

More information can be found [here](https://developers.yubico.com/pam-u2f/).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.control`

This option sets pam "control". If you want to have multi factor authentication, use "required". If you want to use U2F device instead of regular password, use "sufficient".

Read `pam.conf(5)` for better understanding of this option.

**Type:** `one of "required", "requisite", "sufficient", "optional"`

**Default:**

```nix
"sufficient"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings`

Options to pass to the PAM module.

Boolean values render just the key if true, and nothing if false. Null values are ignored. All other values are rendered as key-value pairs.

**Type:** `open submodule of attribute set of (null or boolean or string or signed integer or path in the Nix store)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  authfile = "/etc/u2f_keys";
  authpending_file = "";
  pinverification = 1;
  userpresence = 0;
}
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.appid`

By default `pam-u2f` module sets the application ID to `pam://$HOSTNAME`.

When using `pamu2fcfg`, you can specify your application ID with the `-i` flag.

More information can be found [here](https://developers.yubico.com/pam-u2f/Manuals/pam_u2f.8.html)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.authfile`

By default `pam-u2f` module reads the keys from `$XDG_CONFIG_HOME/Yubico/u2f_keys` (or `$HOME/.config/Yubico/u2f_keys` if XDG variable is not set).

If you want to change auth file locations or centralize database (for example use `/etc/u2f-mappings`) you can set this option.

File format is: `username:first_keyHandle,first_public_key: second_keyHandle,second_public_key` This file can be generated using `pamu2fcfg` command.

More information can be found [here](https://developers.yubico.com/pam-u2f/).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.cue`

By default `pam-u2f` module does not inform user that he needs to use the u2f device, it just waits without a prompt.

If you set this option to `true`, `cue` option is added to `pam-u2f` module and reminder message will be displayed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.cue_prompt`

Set individual prompt message for cue mode. By setting this option, you can set a message to be shown by the [`security.pam.u2f.settings.cue`](#securitypamu2fsettingscue) option.

Requires [`security.pam.u2f.settings.cue`](#securitypamu2fsettingscue) to be set to `true`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.debug`

Debug output to stderr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.interactive`

Set to prompt a message and wait before testing the presence of a U2F device. Recommended if your device doesn’t have a tactile trigger.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.origin`

By default `pam-u2f` module sets the origin to `pam://$HOSTNAME`. Setting origin to an host independent value will allow you to reuse credentials across machines

When using `pamu2fcfg`, you can specify the origin with the `-o` flag.

More information can be found [here](https://developers.yubico.com/pam-u2f/Manuals/pam_u2f.8.html)

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.u2f.settings.prompt`

Set individual prompt message for interactive mode. By setting this option, you can set a message to be shown by the [`security.pam.u2f.settings.interactive`](#securitypamu2fsettingsinteractive) option.

Requires [`security.pam.u2f.settings.interactive`](#securitypamu2fsettingsinteractive) to be set to `true`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.ussh.enable`

Enables Uber's USSH PAM (`pam-ussh`) module.

This is similar to `pam-ssh-agent`, except that the presence of a CA-signed SSH key with a valid principal is checked instead.

Note that this module must both be enabled using this option and on a per-PAM-service level as well (using `usshAuth`).

More information can be found [here](https://github.com/uber/pam-ussh).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.ussh.authorizedPrincipals`

Comma-separated list of authorized principals to permit; if the user presents a certificate with one of these principals, then they will be authorized.

Note that `pam-ussh` also requires that the certificate contain a principal matching the user's username. The principals from this list are in addition to those principals.

Mutually exclusive with `authorizedPrincipalsFile`.

**Type:** `null or strings concatenated with ","`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.ussh.authorizedPrincipalsFile`

Path to a list of principals; if the user presents a certificate with one of these principals, then they will be authorized.

Note that `pam-ussh` also requires that the certificate contain a principal matching the user's username. The principals from this file are in addition to those principals.

Mutually exclusive with `authorizedPrincipals`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.ussh.caFile`

By default `pam-ussh` reads the trusted user CA keys from `/etc/ssh/trusted_user_ca`.

This should be set the same as your `TrustedUserCAKeys` option for sshd.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.ussh.control`

This option sets pam "control". If you want to have multi factor authentication, use "required". If you want to use the SSH certificate instead of the regular password, use "sufficient".

Read `pam.conf(5)` for better understanding of this option.

**Type:** `one of "required", "requisite", "sufficient", "optional"`

**Default:**

```nix
"sufficient"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.ussh.group`

If set, then the authenticating user must be a member of this group to use this module.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.yubico.enable`

Enables Yubico PAM (`yubico-pam`) module.

If set, users listed in `~/.yubico/authorized_yubikeys` are able to log in with the associated Yubikey tokens.

The file must have only one line: `username:yubikey_token_id1:yubikey_token_id2` More information can be found [here](https://developers.yubico.com/yubico-pam/).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.yubico.challengeResponsePath`

If not null, set the path used by yubico pam module where the challenge expected response is stored.

More information can be found [here](https://developers.yubico.com/yubico-pam/Authentication_Using_Challenge-Response.html).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.yubico.control`

This option sets pam "control". If you want to have multi factor authentication, use "required". If you want to use Yubikey instead of regular password, use "sufficient".

Read `pam.conf(5)` for better understanding of this option.

**Type:** `one of "required", "requisite", "sufficient", "optional"`

**Default:**

```nix
"sufficient"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.yubico.debug`

Debug output to stderr.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.yubico.id`

client id

**Type:** `string`

**Example:**

```nix
"42"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.yubico.mode`

Mode of operation.

Use "client" for online validation with a YubiKey validation service such as the YubiCloud.

Use "challenge-response" for offline validation using YubiKeys with HMAC-SHA-1 Challenge-Response configurations. See the man-page `ykpamcfg(1)` for further details on how to configure offline Challenge-Response validation.

More information can be found [here](https://developers.yubico.com/yubico-pam/Authentication_Using_Challenge-Response.html).

**Type:** `one of "client", "challenge-response"`

**Default:**

```nix
"client"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.zfs.enable`

Enable unlocking and mounting of encrypted ZFS home dataset at login.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.zfs.homes`

Prefix of home datasets. This value will be concatenated with `"/" + <username>` in order to determine the home dataset to unlock.

**Type:** `string`

**Default:**

```nix
"rpool/home"
```

**Example:**

```nix
"rpool/home"
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.zfs.mountRecursively`

Mount child datasets of home dataset.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

## `security.pam.zfs.noUnmount`

Do not unmount home dataset on logout.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/pam.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/pam.nix)

---
title: "services.openssh"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openssh"
license: "MIT"
options: 47
---

# services.openssh

## `services.openssh.enable`

Whether to enable the OpenSSH secure shell daemon, which allows secure remote logins.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.enableRecommendedAlgorithms`

Use algorithms curated and recommended by NixOS.

Set to false to use upstream's default algorithms.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.package`

OpenSSH package to use for sshd.

**Type:** `package`

**Default:**

```nix
programs.ssh.package
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.allowSFTP`

Whether to enable the SFTP subsystem in the SSH daemon. This enables the use of commands such as `sftp` and `sshfs`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.authorizedKeysCommand`

Specifies a program to be used to look up the user's public keys. The program must be owned by root, not writable by group or others and specified by an absolute path.

**Type:** `string`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.authorizedKeysCommandUser`

Specifies the user under whose account the AuthorizedKeysCommand is run. It is recommended to use a dedicated user that has no other role on the host than running authorized keys commands.

**Type:** `string`

**Default:**

```nix
"nobody"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.authorizedKeysFiles`

Specify the rules for which files to read on the host.

This is an advanced option. If you're looking to configure user keys, you can generally use [`users.users.<name>.openssh.authorizedKeys.keys`](../users/users.md#usersusersnameopensshauthorizedkeyskeys) or [`users.users.<name>.openssh.authorizedKeys.keyFiles`](../users/users.md#usersusersnameopensshauthorizedkeyskeyfiles).

These are paths relative to the host root file system or home directories and they are subject to certain token expansion rules. See AuthorizedKeysFile in man sshd_config for details.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.authorizedKeysInHomedir`

Enables the use of the `~/.ssh/authorized_keys` file.

Otherwise, the only files trusted by default are those in `/etc/ssh/authorized_keys.d`, *i.e.* SSH keys from [`users.users.<name>.openssh.authorizedKeys.keys`](../users/users.md#usersusersnameopensshauthorizedkeyskeys).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.extraConfig`

Verbatim contents of `sshd_config`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.generateHostKeys`

Whether to generate SSH host keys.

This can be enabled explicitly if you want to generate host keys but don't want to enable the SSH daemon.

**Type:** `boolean`

**Default:**

```nix
services.openssh.enable
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.hostKeys`

NixOS can automatically generate SSH host keys. This option specifies the path, type and size of each key. See `ssh-keygen(1)` for supported types and sizes.

**Type:** `list of (attribute set)`

**Default:**

```nix
[
  {
    bits = 4096;
    path = "/etc/ssh/ssh_host_rsa_key";
    type = "rsa";
  }
  {
    path = "/etc/ssh/ssh_host_ed25519_key";
    type = "ed25519";
  }
  {
    path = "/etc/ssh/ssh_host_mldsa44_ed25519_key";
    type = "mldsa44-ed25519";
  }
]
```

**Example:**

```nix
[
  {
    bits = 4096;
    openSSHFormat = true;
    path = "/etc/ssh/ssh_host_rsa_key";
    type = "rsa";
  }
  {
    comment = "key comment";
    path = "/etc/ssh/ssh_host_ed25519_key";
    type = "ed25519";
  }
]
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.knownHosts`

Alias of [`programs.ssh.knownHosts`](../programs/ssh.md#programssshknownhosts).

**Type:** `attribute set of (submodule)`

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.knownHosts.<name>.certAuthority`

This public key is an SSH certificate authority, rather than an individual host's key.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ssh.nix)

## `services.openssh.knownHosts.<name>.extraHostNames`

A list of additional host names and/or IP numbers used for accessing the host's ssh service. This list is ignored if `hostNames` is set explicitly.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ssh.nix)

## `services.openssh.knownHosts.<name>.hostNames`

A list of host names and/or IP numbers used for accessing the host's ssh service. This list includes the name of the containing `knownHosts` attribute by default for convenience. If you wish to configure multiple host keys for the same host use multiple `knownHosts` entries with different attribute names and the same `hostNames` list.

**Type:** `list of string`

**Default:**

```nix
[ ‹name› ] ++ config.services.openssh.knownHosts.<name>.extraHostNames
```

**Declared in:** [nixos/modules/programs/ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ssh.nix)

## `services.openssh.knownHosts.<name>.publicKey`

The public key data for the host. You can fetch a public key from a running SSH server with the `ssh-keyscan` command. The public key should not include any host names, only the key type and the key itself.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ecdsa-sha2-nistp521 AAAAE2VjZHN...UEPg=="
```

**Declared in:** [nixos/modules/programs/ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ssh.nix)

## `services.openssh.knownHosts.<name>.publicKeyFile`

The path to the public key file for the host. The public key file is read at build time and saved in the Nix store. You can fetch a public key file from a running SSH server with the `ssh-keyscan` command. The content of the file should follow the same format as described for the `publicKey` option. Only a single key is supported. If a host has multiple keys, use [`programs.ssh.knownHostsFiles`](../programs/ssh.md#programssshknownhostsfiles) instead.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/programs/ssh.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ssh.nix)

## `services.openssh.listenAddresses`

List of addresses and ports to listen on (ListenAddress directive in config). If port is not specified for address sshd will listen on all ports specified by `ports` option. NOTE: this will override default listening on all local addresses and port 22. NOTE: setting this option won't automatically enable given ports in firewall configuration. NOTE: If the IP address is not available at boot time, the following has to be added to make sure sshd will wait for dhcp configuration:

```nix
systemd.services.sshd = {
  wants = [ "network-online.target" ];
  after = [ "network-online.target" ];
};
```

See the following issue for details: <https://github.com/NixOS/nixpkgs/issues/105570>

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    addr = "192.168.3.1";
    port = 22;
  }
  {
    addr = "0.0.0.0";
    port = 64022;
  }
]
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.listenAddresses.*.addr`

Host, IPv4 or IPv6 address to listen to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.listenAddresses.*.port`

Port to listen to.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.openFirewall`

Whether to automatically open the specified ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.ports`

Specifies on which ports the SSH daemon listens.

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[
  22
]
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings`

Configuration for `sshd_config(5)`.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  UseDns = true;
  PasswordAuthentication = false;
}
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.AcceptEnv`

Specifies what environment variables sent by the client will be copied into the session's environment. The TERM environment variable is always accepted whenever the client requests a pseudo-terminal as it is required by the protocol.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.AllowGroups`

If specified, login is allowed only for users part of the listed groups. See `sshd_config(5)` for details.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.AllowUsers`

If specified, login is allowed only for the listed users. See `sshd_config(5)` for details.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.AuthorizedPrincipalsFile`

Specifies a file that lists principal names that are accepted for certificate authentication. The default is `"none"`, i.e. not to use a principals file.

**Type:** `null or string`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.Banner`

The file whose contents are sent to the remote user before authentication.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/ssh/banner"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.Ciphers`

Allowed ciphers

Defaults to a curated set of algorithms. Set enableRecommendedAlgorithms to false to use upstream's defaults.

**Type:** `null or (list of string)`

**Default:**

```nix
''
  if config.services.openssh.enableRecommendedAlgorithms then
    [
      "chacha20-poly1305@openssh.com"
      "aes256-gcm@openssh.com"
      "aes128-gcm@openssh.com"
      "aes256-ctr"
      "aes192-ctr"
      "aes128-ctr"
    ]
  else
    null;
''
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.DenyGroups`

If specified, login is denied for all users part of the listed groups. Takes precedence over [`services.openssh.settings.AllowGroups`](#servicesopensshsettingsallowgroups). See `sshd_config(5)` for details.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.DenyUsers`

If specified, login is denied for all listed users. Takes precedence over [`services.openssh.settings.AllowUsers`](#servicesopensshsettingsallowusers). See `sshd_config(5)` for details.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.GatewayPorts`

Specifies whether remote hosts are allowed to connect to ports forwarded for the client. See `sshd_config(5)`.

**Type:** `null or string`

**Default:**

```nix
"no"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.KbdInteractiveAuthentication`

Specifies whether keyboard-interactive authentication is allowed.

**Type:** `null or boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.KexAlgorithms`

Allowed key exchange algorithms

Defaults to a curated set of algorithms. Set enableRecommendedAlgorithms to false to use upstream's defaults.

**Type:** `null or (list of string)`

**Default:**

```nix
''
  if config.services.openssh.enableRecommendedAlgorithms then
    [
      "mlkem768x25519-sha256"
      "sntrup761x25519-sha512"
      "sntrup761x25519-sha512@openssh.com"
      "curve25519-sha256"
      "curve25519-sha256@libssh.org"
      "diffie-hellman-group-exchange-sha256"
    ]
  else
    null;
''
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.LogLevel`

Gives the verbosity level that is used when logging messages from `sshd(8)`. Logging with a DEBUG level violates the privacy of users and is not recommended.

**Type:** `null or one of "QUIET", "FATAL", "ERROR", "INFO", "VERBOSE", "DEBUG", "DEBUG1", "DEBUG2", "DEBUG3"`

**Default:**

```nix
"INFO"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.Macs`

Allowed MACs

Defaults to a curated set of algorithms. Set enableRecommendedAlgorithms to false to use upstream's defaults.

**Type:** `null or (list of string)`

**Default:**

```nix
''
  if config.services.openssh.enableRecommendedAlgorithms then
    [
      "hmac-sha2-512-etm@openssh.com"
      "hmac-sha2-256-etm@openssh.com"
      "umac-128-etm@openssh.com"
    ]
  else
    null;
''
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.ModuliFile`

Specifies the `moduli(5)` file to use for Diffie-Hellman key exchange.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.openssh.package}/etc/ssh/moduli"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.PasswordAuthentication`

Specifies whether password authentication is allowed.

**Type:** `null or boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.PermitRootLogin`

Whether the root user can login using ssh.

**Type:** `null or one of "yes", "without-password", "prohibit-password", "forced-commands-only", "no"`

**Default:**

```nix
"prohibit-password"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.PrintMotd`

Whether to enable printing /etc/motd when a user logs in interactively.

**Type:** `null or boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.StrictModes`

Whether sshd should check file modes and ownership of directories

**Type:** `null or boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.UseDns`

Specifies whether `sshd(8)` should look up the remote host name, and to check that the resolved host name for the remote IP address maps back to the very same IP address. If this option is set to no (the default) then only addresses and not host names may be used in ~/.ssh/authorized_keys from and sshd_config Match Host directives.

**Type:** `null or boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.UsePAM`

Whether to enable PAM authentication.

**Type:** `null or boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.settings.X11Forwarding`

Whether to allow X11 connections to be forwarded.

**Type:** `null or boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.sftpFlags`

Commandline flags to add to sftp-server.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-f AUTHPRIV"
  "-l INFO"
]
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.sftpServerExecutable`

The sftp server executable. Can be a path or "internal-sftp" to use the sftp server built into the sshd binary.

**Type:** `string`

**Example:**

```nix
"internal-sftp"
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

## `services.openssh.startWhenNeeded`

If set, `sshd` is socket-activated; that is, instead of having it permanently running as a daemon, systemd will start an instance for each incoming connection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ssh/sshd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ssh/sshd.nix)

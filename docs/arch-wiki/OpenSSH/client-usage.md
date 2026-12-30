---
title: "OpenSSH: Client usage"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenSSH#Client_usage"
license: "GFDL-1.3-or-later"
aliases: ["Sshd"]
categories: ["Secure Shell", "Servers", "OpenBSD"]
revision: 888863
updated: "2026-10-27"
part_of: "OpenSSH.md"
---

# OpenSSH: Client usage

To connect to a server, run:

```
$ ssh -p port user@server-address
```

If the server only allows public-key authentication, follow [SSH keys](../SSH_keys.md).

## Configuration

You can configure OpenSSH by putting options into `~/.ssh/config` for the current user or `/etc/ssh/ssh_config` for all users. You can also use `/etc/ssh/ssh_config.d/*.conf` drop-in files to split configuration concerns.

The client can be configured to store common options and hosts. All options can be declared globally or restricted to specific hosts. For example:

`~/.ssh/config`
```
# global options
User user1

# host-specific options
Host myserver
    Hostname server-address
    Port     port
    User     user2
```

With such a configuration, the following commands are equivalent

```
$ ssh -p port user2@server-address
$ ssh myserver
```

See [ssh_config(5)](https://man.archlinux.org/man/ssh_config.5) for more information.

Some options do not have command line switch equivalents, but you can specify configuration options on the command line with `-o`. For example `-oKexAlgorithms=+diffie-hellman-group1-sha1`.

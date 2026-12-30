---
title: "Prosody"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Prosody"
license: "GFDL-1.3-or-later"
categories: ["XMPP"]
revision: 887525
updated: "2026-10-11"
---

# Prosody

**Related articles**

- [Openfire](Openfire.md)

From the [official website](https://prosody.im/):

Prosody is a modern XMPP communication server. It aims to be easy to set up and configure, and efficient with system resources. Additionally, for developers it aims to be easy to extend and give a flexible system on which to rapidly develop added functionality, or prototype new protocols.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [prosody](https://archlinux.org/packages/?name=prosody) package.

### Optional dependencies

Prosody has optional dependencies that although not strictly required for its operation, provide useful features.

- **MySQL/Postgresql Backend**

  Allow Prosody to use a MySQL/mariadb/Postgresql backend for better scaling and performance.

  *Requires:* [lua-dbi](https://archlinux.org/packages/?name=lua-dbi)
- **Better Connection Scaling (Recommended)**

  Allow Prosody to use [libevent](https://www.monkey.org/~provos/libevent/) to handle a greater number of simultaneous connections.

  *Requires:* [lua-event](https://aur.archlinux.org/packages/lua-event/) (AUR)
- **Stream Compression**

  Allow Prosody to compress client-to-server streams for compatible clients to save bandwidth.

  *Requires:* [lua-zlib](https://archlinux.org/packages/?name=lua-zlib)

## Configuration

> **Note:** The `posix` module and `pidfile` setting contained in the default configuration file are required for Prosody's proper operation.

The main configuration file is located at `/etc/prosody/prosody.cfg.lua`. Information on how to configure Prosody can be found in Prosody's [documentation](https://prosody.im/doc/configure). The syntax of the configuration file can be checked after any changes are made by running:

```
# prosodyctl check config
```

The tool will show the path of the config file checked, and give advice to better configure Prosody.

### Authentication

The default configuration uses [mod_auth_internal_hashed](https://prosody.im/doc/modules/mod_auth_internal_hashed). If you remove the line, it will default to [mod_auth_internal_plain](https://prosody.im/doc/modules/mod_auth_internal_plain).

### Logging

The [prosody](https://archlinux.org/packages/?name=prosody) package is pre-configured to log to syslog. Thus, by default, Prosody log messages are available in the [systemd journal](Systemd/Journal.md).

## Usage

[Start/enable](Help/Reading.md#control-of-systemd-units) the `prosody.service` systemd service.

Prosody uses the default XMPP ports, 5222 and 5269, for client-to-server and server-to-server communications respectively. Configure your firewall as necessary.

You can manipulate Prosody users by using the `prosodyctl` program. To add a user:

```
# prosodyctl adduser JID
```

> **Tip:** You will likely want to make at least one user an administrator by adding their Jabber ID to the `admins` list in the configuration file.

See [prosodyctl(1)](https://man.archlinux.org/man/prosodyctl.1) for details.

### Security

#### User registration

Prosody supports XMPP's in-band registration [standard](https://xmpp.org/extensions/xep-0077.html), which allows users to register with an XMPP client from within their client and change their passwords. While this is convenient for users it does not allow administrators to moderate the registration of new users. As such, the `register` module is enabled in the default configuration but `allow_registration` is set to `false`. This allows existing users to change their passwords from within their client but does not allow new users to register themselves.

> **Tip:** If you do decide to support new in-band registrations, you will likely find the `watchregistrations` and `welcome` modules useful.

#### Stream encryption

Prosody can utilize TLS certificates to encrypt client-to-server communications (if the proper [dependencies](Prosody.md#optional-dependencies) are installed). See the relevant sections of `prosody.cfg.lua` to configure Prosody to utilize these certificates.

To require encryption for client-to-server communications add the following to your configuration file:

`/etc/prosody/prosody.cfg.lua`
```
Host "*"

    c2s_require_encryption = true
```

Similarly, for server-to-server communications you may do:

`/etc/prosody/prosody.cfg.lua`
```
Host "*"

    s2s_require_encryption = true
```

While requiring client-to-server encryption is generally a good idea, please keep in mind that some popular XMPP services such as Google Talk/Gmail do not support server-to-server encryption.

### Listing users

To see a list of registered users:

```
 # prosodyctl shell user list host
```

Or also, if the account store uses the "internal" data storage:

```
# ls -l /var/lib/prosody/*/accounts/*
```

Alternatively, you can download the module [mod_listusers.lua](https://prosody.im/files/mod_listusers.lua), and use it as

```
# prosodyctl mod_listusers
```

## Removal

After normally uninstalling Prosody with pacman, the `/etc/prosody` and `/var/lib/prosody` directories may be left on your filesystem, and you may want to remove them if you do not plan on reinstalling Prosody.

## Tips and tricks

### Components

Prosody supports XMPP components, which provide extra services to clients. Components are either provided internally by special Prosody modules or externally using the protocol specified in [XEP-0114](https://xmpp.org/extensions/xep-0114.html).

> **Note:** Components must use a different hostname from the `VirtualHost` names defined in `prosody.cfg.lua`. Attempting to host a component on the same hostname as a defined `VirtualHost` **will** result in errors.

By default, Prosody will listen for external components. If you do not plan to use any external components with Prosody you can disable this behavior by adding the following your configuration:

`/etc/prosody/prosody.cfg.lua`
```
component_ports = {}
```

#### Multi-User Chat

A common component used with XMPP servers is Multi-User Chat (MUC), which allows conferences between multiple users. MUC is provided as an internal component with Prosody. To enable MUC add the following to your configuration file:

`/etc/prosody/prosody.cfg.lua`
```
Component "conference.example.com" "muc"
```

This will enable the MUC component on host `conference.example.com`.

### Prosody modules

[Prosody Modules](https://prosody.im/community_modules) is a collection of extra modules not distributed with Prosody. These modules are in various states of development from highly experimental to relatively stable. You should consult a given module's wiki page for more information. An example of an extra module is [pastebin](https://code.google.com/p/prosody-modules/wiki/mod_pastebin), which when loaded will intercept long messages (for example, log file output) and replace them with a link to a pastebin hosted using Prosody's internal HTTP server (provided by the core module, `httpserver`).

To use an extra module download its raw file(s) from the source browser (when viewing a file, search for the link "View raw file"). Alternatively and likely easier, use Mercurial to clone the entire repository:

```
$ hg clone https://hg.prosody.im/prosody-modules/ prosody-modules
```

Now you can copy the module (and any additional files it needs) to Prosody's module directory at `/usr/lib/prosody/modules`. To enable the module add it to your `modules_enabled` list in your `prosody.cfg.lua` for the host or component you wish to use it for. For example, to use the `pastebin` module on a MUC component:

`/etc/prosody/prosody.cfg.lua`
```
Component "conference.example.com" "muc"
    modules_enabled = { "pastebin" }
```

> **Note:** An enforced Prosody convention is that modules are named `mod_foo.lua` but simply enabled by adding `foo` to the `modules_enabled` list.

### Console

> **Warning:** The console does not require any authentication so any user on a multi-user system can connect and issue commands on the console. Therefore it is **not** recommended to enable the `console` module on a multi-user system.

The `console` module provides a telnet console from which administrative operations and queries can be performed. You can connect to the console by issuing:

```
$ telnet localhost 5582
```

You of course need the `telnet` program provided by the `inetutils` package. Use the `help` command in the console to get usage help.

The console even allows you to execute Lua commands directly on the server by preceding a command with `>`. For example to see if a client connection is compressed:

```
> full_sessions["romeo@montague.lit/Resource"].compressed
```

Will return `true` if the connection is compressed or `nil` if it is not.

## Troubleshooting

One of Prosody's primary design principles is to be simple to use and configure. However, issues can still arise (and likely will as is the case with any complex software). If you encounter a problem there are a variety of steps you can take to narrow down the cause:

- **Check for known issues**: Look at the [release notes](https://prosody.im/doc/release) for your Prosody version to see if your issue is listed as a known issue. Also check the [issue tracker](https://prosody.im/issues/list) to see if your issue has already been reported.
- **Check configuration syntax**: Run `luac5.1 -p /etc/prosody/prosody.cfg.lua` to check for any syntax errors in your configuration file. If there is no output your syntax is fine.
- **Check the log**: Errors are only logged if there is a critical problem so always address those issues. If you think you have a very low level issue (like protocol compatibility between clients and servers with Prosody) then you can enable the very verbose debug level logging.
- **Check permissions**: The Prosody package should add a new `prosody` user and group to your system and set appropriate permissions, but it is always good to double check. Ensure that `/etc/prosody` and `/var/lib/prosody` are owned by the `prosody` user and that the user has appropriate permissions to read and write to those paths and all contained files.
- **Check listening ports**: When troubleshooting connection issues make sure that Prosody is actually listening for connections. You may do so by running `ss -tul` and making sure that `xmpp-client` (port 5222) and `xmpp-server` (port 5269) are listed.
- **Restart**: Like most things, it does not hurt to [restart](Help/Reading.md#control-of-systemd-units) `prosody.service` to see if it resolves an issue.

If you are unable to resolve your issue yourself there are a variety of resources you can use to seek help. In order of immediacy with which you will likely receive help:

1. XMPP Conference: `prosody@conference.prosody.im`
2. Mailing List: `prosody-users@googlegroups.com`, [web interface](https://groups.google.com/forum/#!forum/prosody-users)
3. [Arch Forums](https://bbs.archlinux.org/viewforum.php?id=4) (for package issues)

## Development

A development packages is maintained for Prosody in the AUR, [prosody-hg](https://aur.archlinux.org/packages/prosody-hg/) (AUR). `prosody-hg` tracks the [Mercurial](https://www.selenic.com/mercurial/wiki/) repository tip for Prosody and will always contain the latest code as it is checked in. Both packages are built similarly to the stable package.

## Communication

- Mailing Lists: [prosody-dev](https://groups.google.com/forum/#!forum/prosody-dev), [prosody-users](https://groups.google.com/forum/#!forum/prosody-users)
- Conference: `prosody@conference.prosody.im`
- Blog: [Prosodical Thoughts](https://blog.prosody.im/)

## See also

- [Official documentation](https://prosody.im/doc)
- [Prosodical Thoughts](https://blog.prosody.im/) (Blog)
- [Issue Tracker](https://prosody.im/issues/)
- [Prosody Modules](https://hg.prosody.im/prosody-modules/) (Extra Modules)

---
title: "libvirt: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Configuration"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Configuration

Libvirt can manage QEMU virtual machines in two modes, system and session[\[1\]](https://libvirt.org/drvqemu.html#connections-to-qemu-driver)[\[2\]](https://wiki.libvirt.org/FAQ.html#what-is-the-difference-between-qemu-system-and-qemu-session-which-one-should-i-use):

- **system** URIs connect to the libvirtd daemon running as root which is launched at system startup. Virtual machines created and run using 'system' are usually launched as root, unless configured otherwise (for example in `/etc/libvirt/qemu.conf`)
- **session** URIs launch a libvirtd instance as your local user, and all virtual machines are run with local user permissions.

Regarding their pros and cons:

- Virtual machine auto-starting on host boot only works for 'system', and the root libvirtd instance has necessary permissions to use proper networking via bridges or virtual networks. `qemu:///system` is generally what tools like virt-manager default to.
- `qemu:///session` has a serious drawback: since the libvirtd instance does not have sufficient privileges, the only out of the box network option is qemu's usermode networking, which has non-obvious limitations, so its usage is discouraged ([more info on qemu networking options](https://web.archive.org/web/20210426155203/https://people.gnome.org/~markmc/qemu-networking.html))
  The benefit of `qemu:///session` is that permission issues vanish: disk images can easily be stored in $HOME, serial PTYs are owned by the user, etc.

For ***system***-level administration (i.e. global settings and image-*volume* location), libvirt minimally requires [setting up authorization](configuration.md#set-up-authentication), and [starting the daemon](configuration.md#daemon).

For user-***session*** administration, daemon setup and configuration is *not* required; however, authorization is limited to local abilities; the front-end will launch a local instance of the **libvirtd** daemon.

## Set up authentication

From [libvirt: Connection authentication](https://libvirt.org/auth.html#ACL_server_config):

The libvirt daemon allows the administrator to choose the authentication mechanisms used for client connections on each network socket independently. This is primarily controlled via the libvirt daemon master config file in `/etc/libvirt/libvirtd.conf`. Each of the libvirt sockets can have its authentication mechanism configured independently. There is currently a choice of `none`, `polkit` and `sasl`.

### Using libvirt group

The easiest way to ensure your user has access to libvirt daemon is to add member to `libvirt` [user group](../Users_and_groups.md#group-management).

Members of the `libvirt` group have password-less access to the RW daemon socket by default.

### Using polkit

Because [libvirt](https://archlinux.org/packages/?name=libvirt) pulls [polkit](https://archlinux.org/packages/?name=polkit) as a dependency during installation, [polkit](../Polkit.md) is used as the default value for the `unix_sock_auth` parameter ([source](https://libvirt.org/auth.html#ACL_server_polkit)). [File-based permissions](configuration.md#authenticate-with-file-based-permissions) remain nevertheless available.

> **Note:** A system reboot may be required before authenticating with `polkit` works correctly.

The *libvirt* daemon provides two [polkit actions](../Polkit.md#actions) in `/usr/share/polkit-1/actions/org.libvirt.unix.policy`:

- `org.libvirt.unix.manage` for full management access (RW daemon socket), and
- `org.libvirt.unix.monitor` for monitoring only access (read-only socket).

The default policy for the RW daemon socket will require to authenticate as an admin. This is akin to [sudo](../Sudo.md) auth, but does not require that the client application ultimately run as root. Default policy will still allow any application to connect to the RO socket.

Arch defaults to consider anybody in the `wheel` group as an administrator: this is defined in `/usr/share/polkit-1/rules.d/50-default.rules` (see [Polkit#Administrator identities](../Polkit.md#administrator-identities)). Therefore there is no need to create a new group and rule file **if your user is a member of the `wheel` group**: upon connection to the RW socket (e.g. via [virt-manager](https://archlinux.org/packages/?name=virt-manager)) you will be prompted for your user's password.

> **Note:** Prompting for a password relies on the presence of an [authentication agent](../Polkit.md#authentication-agents) on the system. Console users may face an issue with the default `pkttyagent` agent which may or may not work properly.

> **Tip:** If you want to configure password-less authentication, see [Polkit#Bypass password prompt](../Polkit.md#bypass-password-prompt).

You may change the group authorized to access the RW daemon socket. As an example, to authorize the `mykvm` group, create the following file:

`/etc/polkit-1/rules.d/50-libvirt.rules`
```
/* Allow users in mykvm group to manage the libvirt
daemon without authentication */
polkit.addRule(function(action, subject) {
    if (action.id == "org.libvirt.unix.manage" &&
        subject.isInGroup("mykvm")) {
            return polkit.Result.YES;
    }
});
```

Then [add yourself](../Users_and_groups.md#other-examples-of-user-management) to the `mykvm` group and relogin. Replace *mykvm* with any group of your preference just make sure it exists and that your user is a member of it (see [Users and groups](../Users_and_groups.md) for more information).

Do not forget to relogin for group changes to take effect.

### Authenticate with file-based permissions

To define file-based permissions for users in the *libvirt* group to manage virtual machines, uncomment and define:

`/etc/libvirt/libvirtd.conf`
```
#unix_sock_group = "libvirt"
#unix_sock_ro_perms = "0777"  # set to 0770 to deny non-group libvirt users
#unix_sock_rw_perms = "0770"
#auth_unix_ro = "none"
#auth_unix_rw = "none"
```

While some guides mention changed permissions of certain libvirt directories to ease management, keep in mind permissions are lost on package update. To edit these system directories, root user is expected.

## Daemon

> **Note:** Libvirt is moving from a single monolithic daemon to separate modular daemons, with the intention to remove the monolithic daemon in the future. See [Libvirt daemons](https://libvirt.org/daemons.html#modular-driver-daemons) for more information.

[Start](../Help/Reading.md#control-of-systemd-units) both `libvirtd.service` and `virtlogd.service`. Optionally [enable](../Help/Reading.md#control-of-systemd-units) `libvirtd.service` (which will also enable `virtlogd.socket` and `virtlockd.socket` [units](../Systemd.md#using-units), so there is NO need to also enable `virtlogd.service`).

Another possibility is to only [start/enable](../Help/Reading.md#control-of-systemd-units) `libvirtd.socket` and `virtlogd.socket` for on-demand socket activation.

## Unencrypt TCP/IP sockets

> **Warning:** This method is used to help remote domain, connection speed for trusted networks. This is the least secure connection method. This should *only* be used for testing or use over a secure, private, and trusted network. SASL is not enabled here, so all TCP traffic is *cleartext*. For real world use *always* enable SASL.

Edit `/etc/libvirt/libvirtd.conf`:

`/etc/libvirt/libvirtd.conf`
```
listen_tls = 0
listen_tcp = 1
auth_tcp="none"
```

It is also necessary to start the server in listening mode by editing `/etc/conf.d/libvirtd`:

`/etc/conf.d/libvirtd`
```
LIBVIRTD_ARGS="--listen"
```

## Access virtual machines using their hostnames

For host access to guests on non-isolated, bridged networks, enable the `libvirt` and/or `libvirt_guest` NSS modules provided by [libvirt](https://archlinux.org/packages/?name=libvirt). For the comparison of the two modules and technical details, see [libvirt documentation](https://libvirt.org/nss.html).

Add desired modules in [nsswitch.conf(5)](https://man.archlinux.org/man/nsswitch.conf.5):

`/etc/nsswitch.conf`
```
hosts: files libvirt libvirt_guest dns myhostname
```

> **Note:** While commands such as `ping` and `ssh` should work with virtual machine hostnames, commands such as `host` and `nslookup` may fail or produce unexpected results because they rely on DNS. Use `getent hosts vm-hostname` instead.

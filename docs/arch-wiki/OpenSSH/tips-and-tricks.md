---
title: "OpenSSH: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenSSH#Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["Sshd"]
categories: ["Secure Shell", "Servers", "OpenBSD"]
revision: 888863
updated: "2026-10-27"
part_of: "OpenSSH.md"
---

# OpenSSH: Tips and tricks

## Encrypted SOCKS tunnel

This can be useful for laptop users connect to unsafe wireless connections. The only requirement is an SSH server running at a somewhat secure location, like your home or at work. It might be useful to use a dynamic DNS service like [DynDNS](https://dyn.com/dns/) so you do not have to remember your IP address.

### Start the connection

```
$ ssh -TND 4711 user@host
```

The `N` flag disables the interactive prompt, and the `D` flag specifies the local port on which to listen on (you can choose any port number). The `T` flag disables pseudo-tty allocation.

Perhaps add the verbose (`-v`) flag, to verify the connection.

### Configure your browser (or other programs)

The above step is useful only in combination with a web browser or another program. Since SSH supports both SOCKS v4 and SOCKS v5, you can use either.

- For Firefox:

1. Go to *Preferences > General > Network Settings* and click on *Settings...*.
2. In the new window, check the *Manual proxy configuration* option and enter `localhost` in the *SOCKS host* text field, and the port number in the *Port* text field (`4711` in the example above).
3. Restart Firefox.
   > **Note:** Firefox does not automatically make DNS requests through the SOCKS tunnel. This can be mitigated by checking the *Proxy DNS when using SOCKS vN* (v4 or v5).

- For Chromium:

1. You can set the SOCKS settings as environment variables or as command line options. For example, add one of the following functions to your `.bashrc`:
   ```
   secure_chromium() {
       local port=4711
       export SOCKS_SERVER=localhost:$port
       export SOCKS_VERSION=5
       (chromium > /dev/null 2>&1 &)
   }

   secure_chromium() {
       local port=4711
       (chromium --proxy-server="socks://localhost:$port" > /dev/null 2>&1 &)
   }
   ```
2. Open a terminal and run:
   ```
   $ secure_chromium
   ```

### Set up a local TUN interface

This is more complicated initially, but results in you not having to manually configure every application to use the SOCKS proxy. It requires setting up a local TUN interface and routing traffic through it.

See [VPN over SSH#Set up badvpn and tunnel interface](../VPN_over_SSH.md#set-up-badvpn-and-tunnel-interface).

## X11 forwarding

X11 forwarding is a mechanism that allows graphical interfaces of X11 programs running on a remote system to be displayed on a local client machine. For X11 forwarding the remote host does not need to have a full X11 system installed; however, it needs at least to have *xauth* installed. *xauth* is a utility that maintains `Xauthority` configurations used by server and client for authentication of X11 session ([source](http://xmodulo.com/2012/11/how-to-enable-x11-forwarding-using-ssh.html)).

> **Warning:** X11 forwarding has important security implications which should be at least acknowledged by reading relevant sections of [ssh(1)](https://man.archlinux.org/man/ssh.1), [sshd_config(5)](https://man.archlinux.org/man/sshd_config.5), and [ssh_config(5)](https://man.archlinux.org/man/ssh_config.5) manual pages. See also [this StackExchange question.](https://security.stackexchange.com/questions/14815/security-concerns-with-x11-forwarding)

### Setup

#### Remote

- [install](../Help/Reading.md#installation-of-packages) the [xorg-xauth](https://archlinux.org/packages/?name=xorg-xauth) packages
- in `/etc/ssh/sshd_config`:
  - set `X11Forwarding` to *yes*
  - verify that `AllowTcpForwarding` and `X11UseLocalhost` options are set to *yes*, and that `X11DisplayOffset` is set to *10* (those are the default values if nothing has been changed, see [sshd_config(5)](https://man.archlinux.org/man/sshd_config.5))
- then [restart](../Help/Reading.md#control-of-systemd-units) the [*sshd* daemon](server-usage.md#daemon-management).

#### Client

- [install](../Help/Reading.md#installation-of-packages) the [xorg-xauth](https://archlinux.org/packages/?name=xorg-xauth) package
- enable the `ForwardX11` option by either specifying the `-X` switch on the command line for opportunistic connections, or by setting `ForwardX11` to *yes* in the [client's configuration](client-usage.md#configuration).

> **Tip:** You can enable the `ForwardX11Trusted` option (`-Y` switch on the command line) if GUI is drawing badly or you receive errors; this will prevent X11 forwardings from being subjected to the [X11 SECURITY extension](https://www.x.org/wiki/Development/Documentation/Security/) controls. Be sure you have read [the warning](tips-and-tricks.md#x11-forwarding) at the beginning of this section if you do so.

### Usage

Log on to the remote machine normally, specifying the `-X` switch if *ForwardX11* was not enabled in the client's configuration file:

```
$ ssh -X user@host
```

If you receive errors trying to run graphical applications, try *ForwardX11Trusted* instead:

```
$ ssh -Y user@host
```

Given the output `X11 forwarding request failed`, redo the setup for your remote machine. Once the X11 forwarding request succeeds, you can start any X program on the remote server, and it will be forwarded to your local session:

```
$ xclock
```

Error output containing `Can't open display` indicates that `DISPLAY` is improperly set.

Be careful with some applications as they check for a running instance on the local machine. [Firefox](../Firefox.md) is an example: either close the running Firefox instance or use the following start parameter to start a remote instance on the local machine:

```
$ firefox --no-remote
```

If you get "X11 forwarding request failed on channel 0" when you connect (and the server `/var/log/errors.log` shows "Failed to allocate internet-domain X11 display socket"), make sure package [xorg-xauth](https://archlinux.org/packages/?name=xorg-xauth) is installed. If its installation is not working, try to either:

- enable the `AddressFamily any` option in `sshd_config` on the *server*, or
- set the `AddressFamily` option in `sshd_config` on the *server* to inet.

Setting it to inet may fix problems with Ubuntu clients on IPv4.

For running X applications as another user on the SSH server, you need to `xauth add` the authentication line taken from `xauth list` of the SSH logged in user.

> **Tip:** [Here](https://unix.stackexchange.com/a/12772) are [some](https://unix.stackexchange.com/a/46748) useful [links](https://superuser.com/a/805060) for troubleshooting `X11 Forwarding` issues.

## Forwarding other ports

In addition to SSH's built-in support for X11, it can also be used to securely tunnel any TCP connection, by use of local forwarding or remote forwarding.

Local forwarding opens a port on the local machine, connections to which will be forwarded to the remote host and from there on to a given destination. Very often, the forwarding destination will be the same as the remote host, thus providing a secure shell and, e.g. a secure [VNC](../List_of_applications/Internet/remote-desktop.md) connection, to the same machine. Local forwarding is accomplished by means of the `-L` switch and it is accompanying forwarding specification in the form of `<tunnel port>:<destination address>:<destination port>`.

Thus:

```
$ ssh -L 1000:mail.google.com:25 192.168.0.100
```

will use SSH to login to and open a shell on `192.168.0.100`, and will also create a tunnel from the local machine's TCP port 1000 to mail.google.com on port 25. Once established, connections to `localhost:1000` will connect to the Gmail SMTP port. To Google, it will appear that any such connection (though not necessarily the data conveyed over the connection) originated from `192.168.0.100`, and such data will be secure between the local machine and 192.168.0.100, but not between `192.168.0.100` and Google, unless other measures are taken.

Similarly:

```
$ ssh -L 2000:192.168.0.100:6001 192.168.0.100
```

will allow connections to `localhost:2000` which will be transparently sent to the remote host on port 6001. The preceding example is useful for VNC connections using the vncserver utility--part of the [tightvnc](../TigerVNC.md) package--which, though very useful, is explicit about its lack of security.

Remote forwarding allows the remote host to connect to an arbitrary host via the SSH tunnel and the local machine, providing a functional reversal of local forwarding, and is useful for situations where, e.g., the remote host has limited connectivity due to firewalling. It is enabled with the `-R` switch and a forwarding specification in the form of `<tunnel port>:<destination address>:<destination port>`.

Thus:

```
$ ssh -R 3000:irc.libera.chat:6667 192.168.0.200
```

will bring up a shell on `192.168.0.200`, and connections from `192.168.0.200` to itself on port 3000 (the remote host's `localhost:3000`) will be sent over the tunnel to the local machine and then on to irc.libera.chat on port 6667, thus, in this example, allowing the use of IRC programs on the remote host to be used, even if port 6667 would normally be blocked to it.

Both local and remote forwarding can be used to provide a secure "gateway", allowing other computers to take advantage of an SSH tunnel, without actually running SSH or the SSH daemon by providing a bind-address for the start of the tunnel as part of the forwarding specification, e.g. `<tunnel address>:<tunnel port>:<destination address>:<destination port>`. The `<tunnel address>` can be any address on the machine at the start of the tunnel. The address `localhost` allows connections via the `localhost` or loopback interface, and an empty address or `*` allow connections via any interface. By default, forwarding is limited to connections from the machine at the "beginning" of the tunnel, i.e. the `<tunnel address>` is set to `localhost`. Local forwarding requires no additional configuration; however, remote forwarding is limited by the remote server's SSH daemon configuration. See the `GatewayPorts` option in [sshd_config(5)](https://man.archlinux.org/man/sshd_config.5) and `-L address` option in [ssh(1)](https://man.archlinux.org/man/ssh.1) for more information about remote forwarding and local forwarding, respectively.

## Jump hosts

In certain scenarios, there might not be a direct connection to your target SSH daemon, and the use of a jump server (or [bastion server](https://en.wikipedia.org/wiki/bastion_host)) is required. Thus, we attempt to connect together two or more SSH tunnels, and assuming your local keys are authorized against each server in the chain. This is possible using SSH agent forwarding (`-A`) and pseudo-terminal allocation (`-t`) which forwards your local key with the following syntax:

```
$ ssh -A -t -l user1 bastion1 \
  ssh -A -t -l user2 intermediate2 \
  ssh -A -t -l user3 target
```

This can be automated with the ProxyCommand option:

```
$ ssh -o ProxyCommand="ssh -W %h:%p bastion.example.org" targetserver.example.org
```

An easier and more secure way to do this is using the ProxyJump option with the `-J` flag:

```
$ ssh -J user1@bastion1,user2@intermediate2 user3@target
```

Multiple hosts in the `-J` directive can be separated with a comma; they will be connected to in the order listed. The `user...@` part is not required, but can be used. The host specifications for `-J` use the ssh configuration file, so specific per-host options can be set there, if needed.

The main difference between the ProxyCommand and ProxyJump options is that the later does not require a shell on the jumphost. Consequently, this also means that the jumpserver does not require access to the users login credentials or SSH agent forwarding. With the ProxyJump option, the ssh client connects through the jumpserver directly to the target server, establishing an end-to-end encrypted channel between client and target server.

An equivalent of the `-J` flag in the configuration file is the `ProxyJump` option; see [ssh_config(5)](https://man.archlinux.org/man/ssh_config.5) for details.

## Reverse SSH through a relay

The idea is that the client connects to the server via another relay while the server is connected to the same relay using a reverse SSH tunnel. This is useful when the server is behind a NAT, and the relay is a publicly accessible SSH server used as a proxy to which the user has access. Therefore, the prerequisite is that the client's keys are authorized against both the relay and the server, and the server needs to be authorized against the relay as well for the reverse SSH connection.

The following configuration example assumes that `user1` is the user account used on client, `user2` on relay and `user3` on server. First, assuming we will use port 2222, the server needs to establish the reverse tunnel with:

```
$ ssh -R 2222:localhost:22 -N user2@relay
```

Which can also be automated with a startup script, systemd service, [autossh](tips-and-tricks.md#autossh---automatically-restarts-ssh-sessions-and-tunnels) or [sidedoor](https://aur.archlinux.org/packages/sidedoor/) (AUR).

At the client side, the connection is established with:

```
$ ssh -t user2@relay ssh user3@localhost -p 2222
```

> **Note:** `ssh user3@relay -p 2222` would require you to open this port in the firewall of your relay server, as well as to allow connections to this port from other addresses.

The remote command to establish the connection to reverse tunnel can also be defined in relay's `authorized_keys` file by including the `command` field as follows:

`~/.ssh/authorized_keys`
```
command="ssh user3@localhost -p 2222" ssh-ed25519 KEY2 user1@client
```

In this case the connection is established with:

```
$ ssh user2@relay
```

Alternatively, you can add an entry to your ssh configuration that specifies both `RemoteCommand` and `RequestTTY`:

`~/.ssh/config`
```
Host jump-destination
    Hostname relay
    User user2
    RemoteCommand ssh user3@localhost -p 2222
    RequestTTY yes
```

Which will reduce connecting to:

```
$ ssh jump-destination
```

> **Note:** SCP's autocomplete function in client's terminal will not work and even the SCP transfers themselves are not working under some configurations.

## Multiplexing

The SSH daemon usually listens on port 22. However, it is common practice for many public internet hotspots to block all traffic that is not on the regular HTTP/S ports (80 and 443, respectively), thus effectively blocking SSH connections. The immediate solution for this is to have `sshd` listen additionally on one of the whitelisted ports:

`/etc/ssh/sshd_config`
```
Port 22
Port 443
```

However, it is likely that port 443 is already in use by a web server serving HTTPS content, in which case it is possible to use a multiplexer, such as [sslh](https://archlinux.org/packages/?name=sslh), which listens on the multiplexed port and can intelligently forward packets to many services.

## Speeding up SSH

> **This article or section needs expansion.** **Reason:** Changing cipher from default might introduce security implications and must be noted here *if applicable* (Discuss in [Talk:OpenSSH#Trading_security_for_performance?](https://wiki.archlinux.org/title/Talk:OpenSSH#Trading_security_for_performance?))

There are several [client configuration](client-usage.md#configuration) options which can speed up connections either globally or for specific hosts. See [ssh_config(5)](https://man.archlinux.org/man/ssh_config.5) for full descriptions of these options.

- *Use a faster cipher*: on modern CPUs with AESNI instructions, `aes128-gcm@openssh.com` and `aes256-gcm@openssh.com` should offer significantly better performance over openssh's default preferred cipher, usually `chacha20-poly1305@openssh.com`. Cipher can be selected with the `-c` flag. For a permanent effect, put `Ciphers` option in your `~/.ssh/config` with ciphers in new preferred order, e.g.:
  ```
  Ciphers aes128-gcm@openssh.com,aes256-gcm@openssh.com,chacha20-poly1305@openssh.com,aes256-ctr,aes192-ctr,aes128-ctr
  ```

- *Enable or disable compression*: compression can increase speed on slow connections; it is enabled with the `Compression yes` option or the `-C` flag. However, the compression algorithm used is the relatively slow [gzip(1)](https://man.archlinux.org/man/gzip.1) which becomes the bottleneck on fast networks. In order to speed up the connection, one should use the `Compression no` option on local or fast networks.

- *Connection sharing*: you can make all sessions to the same host share a single connection using these options:
  ```
  ControlMaster auto
  ControlPersist yes
  ControlPath ~/.ssh/sockets/socket-%r@%h:%p
  ```
  where `~/.ssh/sockets` can be any directory not writable by other users.

- `ControlPersist` specifies how long the master should wait in the background for new clients after the initial client connection has been closed. Possible values are either:
  - `no` to close the connection immediately after the last client disconnects,
  - a time in seconds,
  - `yes` to wait forever, the connection will never be closed automatically.

- Login time can be shortened by bypassing IPv6 lookup using the `AddressFamily inet` option or `-4` flag.

- Last, if you intend to use SSH for SFTP or SCP, [High Performance SSH/SCP](https://www.psc.edu/index.php/hpn-ssh) can significantly increase throughput by dynamically raising the SSH buffer sizes. Install the package [openssh-hpn](https://aur.archlinux.org/packages/openssh-hpn/) (AUR) to use a patched version of OpenSSH with this enhancement.

## Mounting a remote filesystem with SSHFS

Please refer to the [SSHFS](../SSHFS.md) article to mount a SSH-accessible remote system to a local directory, so you will be able to do any operation on the mounted files with any tool (copy, rename, edit with vim, etc.). *sshfs* is generally preferred over *shfs*, the latter has not been updated since 2004.

## Keep alive

By default, the SSH session automatically logs out if it has been idle for a certain time. To keep the session up, the client can send a keep-alive signal to the server if no data has been received for some time, or symmetrically the server can send messages at regular intervals if it has not heard from the client.

- On the **server** side, `ClientAliveInterval` sets the timeout in seconds after which if no data has been received from the client, *sshd* will send a request for response. The default is 0, no message is sent. For example to request a response every 60 seconds from the client, set the `ClientAliveInterval 60` option in your [server configuration](../OpenSSH.md). See also the `ClientAliveCountMax` and `TCPKeepAlive` options.
- On the **client** side, `ServerAliveInterval` controls the interval between the requests for response sent from the client to the server. For example to request a response every 120 seconds from the server, add the `ServerAliveInterval 120` option to your [client configuration](client-usage.md#configuration). See also the `ServerAliveCountMax` and `TCPKeepAlive` options.

> **Note:** To ensure a session is kept alive, only one of either the client or the server needs to send keep alive requests. If ones control both the servers and the clients, a reasonable choice is to only configure the clients that require a persistent session with a positive `ServerAliveInterval` and leave other clients and servers in their default configuration.

## Automatically restart SSH tunnels with systemd

[systemd](../Systemd.md) can automatically start SSH connections on boot/login *and* restart them when they fail. This makes it a useful tool for maintaining SSH tunnels.

The following service can start an SSH tunnel on login using the connection settings in your [ssh configuration](client-usage.md#configuration). If the connection closes for any reason, it waits 10 seconds before restarting it:

`~/.config/systemd/user/tunnel.service`
```
[Unit]
Description=SSH tunnel to myserver

[Service]
Type=simple
Restart=always
RestartSec=10
ExecStart=/usr/bin/ssh -F %h/.ssh/config -N myserver
```

Then [enable](../Help/Reading.md#control-of-systemd-units) and [start](../Help/Reading.md#control-of-systemd-units) the [user unit](../Systemd/User.md). See [#Keep alive](tips-and-tricks.md#keep-alive) for how to prevent the tunnel from timing out. If you wish to start the tunnel on boot, you might want to [rewrite the unit](../Systemd.md#writing-unit-files) as a system service.

## Autossh - automatically restarts SSH sessions and tunnels

When a session or tunnel cannot be kept alive, for example due to bad network conditions causing client disconnections, you can use [autossh](https://archlinux.org/packages/?name=autossh) to automatically restart them.

Usage examples:

```
$ autossh -M 0 -o "ServerAliveInterval 45" -o "ServerAliveCountMax 2" username@example.com
```

Combined with [SSHFS](../SSHFS.md):

```
$ sshfs -o reconnect,compression=yes,transform_symlinks,ServerAliveInterval=45,ServerAliveCountMax=2,ssh_command='autossh -M 0' username@example.com: /mnt/example 
```

Connecting through a SOCKS-proxy set by [Proxy settings](../Proxy_server.md):

```
$ autossh -M 0 -o "ServerAliveInterval 45" -o "ServerAliveCountMax 2" -NCD 8080 username@example.com 
```

With the `-f` option autossh can be made to run as a background process. Running it this way however means the passphrase cannot be entered interactively.

The session will end once you type `exit` in the session, or the autossh process receives a SIGTERM, SIGINT of SIGKILL signal.

### Run autossh automatically at boot via systemd

If you want to automatically start autossh, you can create a systemd unit file:

`/etc/systemd/system/autossh.service`
```
[Unit]
Description=AutoSSH service for port 2222
After=network.target

[Service]
Environment="AUTOSSH_GATETIME=0"
ExecStart=/usr/bin/autossh -M 0 -NL 2222:localhost:2222 -o TCPKeepAlive=yes foo@bar.com

[Install]
WantedBy=multi-user.target
```

Here `AUTOSSH_GATETIME=0` is an environment variable specifying how long ssh must be up before autossh considers it a successful connection, setting it to 0 autossh also ignores the first run failure of ssh. This may be useful when running autossh at boot. Other environment variables are available at [autossh(1)](https://man.archlinux.org/man/autossh.1). Of course, you can make this unit more complex if necessary (see the systemd documentation for details), and obviously you can use your own options for autossh, but note that the `-f` implying `AUTOSSH_GATETIME=0` does not work with systemd.

Remember to [start](../Help/Reading.md#control-of-systemd-units) and/or [enable](../Help/Reading.md#control-of-systemd-units) the service afterwards.

You may also need to disable `ControlMaster`:

```
ExecStart=/usr/bin/autossh -M 0 -o ControlMaster=no -NL 2222:localhost:2222 -o TCPKeepAlive=yes foo@bar.com
```

> **Tip:** It is also easy to maintain several autossh processes, to keep several tunnels alive. Just create multiple service files with different names.

## Alternative service should SSH daemon fail

For remote or headless servers which rely exclusively on SSH, a failure to start the SSH daemon (e.g., after a system upgrade) may prevent administration access. [systemd](../Systemd.md) offers a simple solution via `OnFailure` option.

Let us suppose the server runs `sshd` and [telnet](../Telnet.md) is the fail-safe alternative of choice. Create a file as follows. Do **not** [enable](../Help/Reading.md#control-of-systemd-units) `telnet.socket`!

`/etc/systemd/system/sshd.service.d/override.conf`
```
[Unit]
OnFailure=telnet.socket
```

That's it. Telnet is not available when `sshd` is running. Should `sshd` fail to start, a telnet session can be opened for recovery.

## Terminal background color based on host

To better distinguish when you are on different hosts, you can set a [different background color based on the kind of host](https://bryangilbert.com/post/etc/term/dynamic-ssh-terminal-background-colors/).

This solution works, but is not universal (ZSH only).

## Network specific configuration

You can use host configuration specific to the network you are connected to using a `Match exec`.

For example, when using [nmcli(1)](https://man.archlinux.org/man/nmcli.1), and the connection is configured (manually or through DHCP) to use a search-domain:

`~/.ssh/config`
```
Match exec "nmcli | grep domains: | grep example.com"
  CanonicalDomains example.com
  # Should you use a different username on this network
  #User username
  # Use a different known_hosts file (for private network or synchronisation)
  #UserKnownHostsFile <network>_known_hosts
```

Another example for `Match host ... exec "..."`: Consider that connecting to `internal.example.com` requires a bastion/proxy (via `ProxyJump`) unless you are already connected via VPN. The fragment `!exec "host internal.example.com"` applies only when `internal.example.com` cannot be looked up via DNS. Various alternatives are discussed at [\[3\]](https://serverfault.com/q/536043/117525).

`~/.ssh/config`
```
Match host internal.example.com !exec "host internal.example.com"
  ProxyJump bastion.example.com
Host internal.example.com
  User foobar
```

## Private networks hostkeys verification

Because different servers on different networks are likely to share a common private IP address, you might want to handle them differently.

> **The factual accuracy of this article or section is disputed.** **Reason:** The best solution would not need a warning to use something else in practice. (Discuss in [Talk:OpenSSH](https://wiki.archlinux.org/title/Talk:OpenSSH))

The best solution is to use the [#Network specific configuration](tips-and-tricks.md#network-specific-configuration) to use a different `UserKnownHostsFile` depending on the network you are on. The second solution, best used as default when you are working on new/prototype networks, would be to simply ignore hostkeys for private networks:

`~/.ssh/config`
```
Host 10.* 192.168.*.* 172.31.* 172.30.* 172.2?.* 172.1?.*
    # Disable HostKey verification
    # Trust HostKey automatically
    StrictHostKeyChecking no
    # Do not save the HostKey
    UserKnownHostsFile=/dev/null
    # Do not display: "Warning: Permanently Added ..."
    LogLevel Error
```

> **The factual accuracy of this article or section is disputed.** **Reason:** The `known_hosts` file records an IP address even when you use hostname to access the server. (Discuss in [Talk:OpenSSH](https://wiki.archlinux.org/title/Talk:OpenSSH))

> **Warning:** In a production environment, make sure to either use the hostname to access the host and/or to use network specific known_hosts files.

## Run command at login

If you are using an interactive session, there are multiple ways to execute a command on login:

- use the `authorized_keys` file on the remote host (see [sshd(8) § AUTHORIZED_KEYS FILE FORMAT](https://man.archlinux.org/man/sshd.8#AUTHORIZED_KEYS_FILE_FORMAT)).
- use `~/.ssh/rc` on the remote host if the server has enabled the `PermitUserRC` option.
- use your [shell configuration file](../Command-line_shell.md#configuration-files) on the remote host. `SSH_CONNECTION` and similar [environment variables](../Environment_variables.md) can be used for detecting a SSH session, see [ssh(1) § ENVIRONMENT](https://man.archlinux.org/man/ssh.1#ENVIRONMENT).

## Agent forwarding

SSH agent forwarding allows you to use your local keys when connected to a server. It is [recommended](https://security.stackexchange.com/questions/7480/risks-of-ssh-to-an-untrusted-host#7504) to only enable agent forwarding for selected hosts.

`~/.ssh/config`
```
Host myserver.com
    ForwardAgent yes
```

Next, configure an [SSH agent](../SSH_keys.md#ssh-agents) and add your local key with *ssh-add*.

If you now connect to a remote server you will be able to connect to other services using your local keys.

## Generating new keys

New server private keys can be generated by:

1. Deleting all the keys, e.g.:
   ```
   # rm /etc/ssh/ssh_host_*_key*
   ```
2. [Restarting](../Help/Reading.md#control-of-systemd-units) `sshdgenkeys.service` or running `ssh-keygen -A` as root.

A more graceful alternative is to transition. First, generate the new host keys:

```
# ssh-keygen -t rsa -b 4096 -f /etc/ssh/ssh_host_rsa_key.new
# ssh-keygen -t ecdsa -b 521 -f /etc/ssh/ssh_host_ecdsa_key.new
# ssh-keygen -t ed25519 -f /etc/ssh/ssh_host_ed25519_key.new
```

Add both old and new keys to `/etc/ssh/sshd_config.d/10-hostkeys.conf`:

```
HostKey /etc/ssh/ssh_host_ecdsa_key
HostKey /etc/ssh/ssh_host_ecdsa_key.new
HostKey /etc/ssh/ssh_host_ed25519_key
HostKey /etc/ssh/ssh_host_ed25519_key.new
HostKey /etc/ssh/ssh_host_rsa_key
HostKey /etc/ssh/ssh_host_rsa_key.new
```

[Restart](../Help/Reading.md#control-of-systemd-units) `sshd.service`.

Clients will learn the host's new key fingerprints and add them to `~/.ssh/known-hosts` the next time they connect to the server.

After a while, the old keys can be removed from `/etc/ssh/sshd_config.d/10-hostkeys.conf`, leaving only the new keys:

```
HostKey /etc/ssh/ssh_host_ecdsa_key.new
HostKey /etc/ssh/ssh_host_ed25519_key.new
HostKey /etc/ssh/ssh_host_rsa_key.new
```

[Restart](../Help/Reading.md#control-of-systemd-units) `sshd.service`, then physically remove the old keys:

```
# rm /etc/ssh/ssh_host_{ecdsa,ed25519,rsa}_key
```

Again, clients will automatically adjust `~/.ssh/known-hosts` to remove fingerprints corresponded to the old keys.

## Run sshd as non-privileged user

You may want to run `sshd` as non-privileged user in containers, or for testing, etc.

Since non-privileged user cannot read host keys in `/etc/ssh`, new host keys must be generated:

```
$ ssh-keygen -q -N "" -t rsa -b 4096 -f /path/to/host/keys/ssh_host_rsa_key
$ ssh-keygen -q -N "" -t ecdsa -f /path/to/host/keys/ssh_host_ecdsa_key
$ ssh-keygen -q -N "" -t ed25519 -f /path/to/host/keys/ssh_host_ed25519_key
```

Create an `sshd_config` file. The example below uses a port higher than 1024, provides a new path to the host keys and disables PAM:

`/path/to/sshd_config`
```
Port 2022
HostKey /path/to/host/keys/ssh_host_rsa_key
HostKey /path/to/host/keys/ssh_host_ecdsa_key
HostKey /path/to/host/keys/ssh/ssh_host_ed25519_key
UsePAM no
```

Run *sshd* with the created config. The `-D` flag disables daemon mode and `-e` redirects output to stderr to allow easy monitoring.

```
$ sshd -f /path/to/sshd_config -D -e
```

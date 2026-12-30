---
title: "OpenSSH: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenSSH#Troubleshooting"
license: "GFDL-1.3-or-later"
aliases: ["Sshd"]
categories: ["Secure Shell", "Servers", "OpenBSD"]
revision: 888863
updated: "2026-10-27"
part_of: "OpenSSH.md"
---

# OpenSSH: Troubleshooting

## Checklist

Check these simple issues before you look any further.

1. The configuration directory `~/.ssh`, its contents should be accessible only by the user (check this on both the client and the server), and the user's home directory should only be writable by the user:
   ```
   $ chmod go-w ~
   $ chmod 700 ~/.ssh
   $ chmod 600 ~/.ssh/*
   $ chown -R $USER ~/.ssh
   ```
2. Check that the client's public key (e.g. `id_ed25519.pub`) is in `~/.ssh/authorized_keys` on the server.
3. Check that you did not limit SSH access with `AllowUsers` or `AllowGroups` in the [server config](../OpenSSH.md).
4. Check if the user has set a password. Sometimes new users who have not yet logged in to the server do not have a password.
5. [Append](../Help/Reading.md#append-add-create-edit) `LogLevel DEBUG` to `/etc/ssh/sshd_config`.
6. Run `journalctl -xe` as root for possible (error) messages.
7. [Restart](../Help/Reading.md#control-of-systemd-units) `sshd` and logout/login on both client and server.

## Connection refused or timeout problem

### Port forwarding

If you are behind a NAT mode/router (which is likely unless you are on a VPS or publicly addressed host), make sure that your router is forwarding incoming ssh connections to your machine. Find the server's internal IP address with `ip addr` and set up your router to forward TCP on your SSH port to that IP. [portforward.com](https://portforward.com) can help with that.

### Is SSH running and listening?

The [ss](../Network_configuration.md#investigate-sockets) utility shows all the processes listening to a TCP port with the following command line:

```
$ ss --tcp --listening
```

If the above command do not show the system is listening to the port `ssh`, then SSH is not running: check the [journal](../Systemd/Journal.md) for errors etc.

### Are there firewall rules blocking the connection?

[Iptables](../Iptables.md) may be blocking connections on port `22`. Check this with:

```
# iptables -nvL
```

and look for rules that might be dropping packets on the `INPUT` chain. Then, if necessary, unblock the port with a command like:

```
# iptables -I INPUT 1 -p tcp --dport 22 -j ACCEPT
```

For more help configuring firewalls, see [firewalls](../Category/Firewalls.md).

### Is the traffic even getting to your computer?

Start a traffic dump on the computer you are having problems with:

```
# tcpdump -lnn -i any port ssh and tcp-syn
```

This should show some basic information, then wait for any matching traffic to happen before displaying it. Try your connection now. If you do not see any output when you attempt to connect, then something outside of your computer is blocking the traffic (e. g., hardware firewall, NAT router etc.).

### Your ISP or a third party blocking default port?

> **Note:** Try this step if you **know** you are not running any firewalls and you know you have configured the router for DMZ or have forwarded the port to your computer and it still does not work. Here you will find diagnostic steps and a possible solution.

In some cases, your ISP might block the default port (SSH port 22) so whatever you try (opening ports, hardening the stack, defending against flood attacks, et al) ends up useless. To confirm this, create a server on all interfaces (0.0.0.0) and connect remotely.

If you get an error message comparable to this:

```
ssh: connect to host www.inet.hr port 22: Connection refused
```

That means the port is **not** being blocked by the ISP, but the server does not run SSH on that port (See [security through obscurity](https://en.wikipedia.org/wiki/Security_through_obscurity)).

However, if you get an error message comparable to this:

```
ssh: connect to host 111.222.333.444 port 22: Operation timed out 
```

That means that something is rejecting your TCP traffic on port 22. Basically that port is stealth, either by your firewall or 3rd party intervention (like an ISP blocking and/or rejecting incoming traffic on port 22). If you know you are not running any firewall on your computer, and you know that Gremlins are not growing in your routers and switches, then your ISP is blocking the traffic.

To double check, you can run Wireshark on your server and listen to traffic on port 22. Since Wireshark is a Layer 2 Packet Sniffing utility, and TCP/UDP are Layer 3 and above (see [IP Network stack](https://en.wikipedia.org/wiki/Internet_protocol_suite)), if you do not receive anything while connecting remotely, a third party is most likely to be blocking the traffic on that port to your server.

#### Diagnosis

[Install](../Help/Reading.md#installation-of-packages) either [tcpdump](https://archlinux.org/packages/?name=tcpdump) or Wireshark with the [wireshark-cli](https://archlinux.org/packages/?name=wireshark-cli) package.

For tcpdump:

```
# tcpdump -ni interface "port 22"
```

For Wireshark:

```
$ tshark -f "tcp port 22" -i interface
```

where `interface` is the network interface for a WAN connection (see `ip a` to check). If you are not receiving any packets while trying to connect remotely, you can be very sure that your ISP is blocking the incoming traffic on port 22.

#### Possible solution

The solution is just to use some other port that the ISP is not blocking. Open the `/etc/ssh/sshd_config` and configure the file to use different ports. For example, add:

```
Port 22
Port 1234
```

Also make sure that other "Port" configuration lines in the file are commented out. Just commenting "Port 22" and putting "Port 1234" will not solve the issue because then sshd will only listen on port 1234. Use both lines to run the SSH server on both ports.

[Restart](../Help/Reading.md#control-of-systemd-units) the server `sshd.service` and you are almost done. You still have to configure your client(s) to use the other port instead of the default port. There are numerous solutions to that problem, but let us cover two of them here.

### Read from socket failed: connection reset by peer

Recent versions of OpenSSH sometimes fail with the above error message when connecting to older ssh servers. This can be worked around by setting various [client options](client-usage.md#configuration) for that host. See [ssh_config(5)](https://man.archlinux.org/man/ssh_config.5) for more information about the following options.

The problem could be the `ecdsa-sha2-nistp*-cert-v01@openssh` elliptical host key algorithms. These can be disabled by setting `HostKeyAlgorithms` to a list excluding those algorithms. On the client side, the `HostKeyAlgorithms` that the client wants to use can also be set by preceding the `HostKeyAlgorithms` list with a `-` to remove the specified algorithms (including wildcards) from the default set (see [ssh_config(5)](https://man.archlinux.org/man/ssh_config.5)). You can check the actually used host key algorithm with `ssh -v server_to_connect_to` in the line that contains `kex: host key algorithm:`.

If that does not work, it could be that the list of ciphers is too long. Set the `Ciphers` option to a shorter list (fewer than 80 characters should be enough). Similarly, you can also try shortening the list of `MACs`.

See also the [discussion](https://web.archive.org/web/20161201015151/https://www.gossamer-threads.com/lists/openssh/dev/51339) on the OpenSSH bug forum.

## "\[your shell\]: No such file or directory" / ssh_exchange_identification problem

One possible cause for this is the need of certain SSH clients to find an absolute path (one returned by `whereis -b [your shell]`, for instance) in `$SHELL`, even if the shell's binary is located in one of the `$PATH` entries.

## "Terminal unknown" or "Error opening terminal" error message

If you receive the above errors upon logging in, this means the server does not recognize your terminal. ncurses applications like nano may fail with the message `Error opening terminal`.

The correct solution is to install the client terminal's terminfo file on the server. This tells console programs on the server how to correctly interact with your terminal. You can get info about current terminfo using `infocmp` and then find out [which package owns it](https://wiki.archlinux.org/title/Pacman#Querying_package_databases).

If you cannot [install](../Help/Reading.md#installation-of-packages) it normally, you can copy your terminfo to your home directory on the server:

```
$ ssh myserver mkdir -p  ~/.terminfo/${TERM:0:1}
$ scp /usr/share/terminfo/${TERM:0:1}/$TERM myserver:~/.terminfo/${TERM:0:1}/
```

After logging in and out from the server the problem should be fixed.

### TERM hack

> **Note:** This should only be used as a last resort.

Alternatively, you can simply set `TERM=xterm` in your environment on the server (e.g. in `.bash_profile`). This will silence the error and allow ncurses applications to run again, but you may experience strange behavior and graphical glitches unless your terminal's control sequences exactly match xterm's.

## Connection closed by x.x.x.x \[preauth\]

If you are seeing this error in your sshd logs, make sure you have set a valid `HostKey`:

`/etc/ssh/sshd_config`
```
HostKey /etc/ssh/ssh_host_ed25519_key
```

## subsystem request failed

Since *OpenSSH* 8.8, *scp* uses *SFTP* as the default protocol for data transfers by requesting the subsystem named `sftp`. If you run *scp* in verbose mode, `scp -v`, you can determine which subsystem your client is using (e.g. `Sending subsystem: <subsystem-name>`). Errors such as `subsystem request failed on channel 0` may be fixed by configuring the server's Subsystem settings: [sshd_config(5) § Subsystem](https://man.archlinux.org/man/sshd_config.5#Subsystem). The server configuration should resemble the example below.

`/etc/ssh/sshd_config`
```
...
Subsystem subsystem-name /path/to/subsystem-executable
...
```

## id_dsa refused

OpenSSH 7.0 deprecated DSA public keys for security reasons and OpenSSH 9.8 is built without support for DSA keys by default. The first OpenSSH release of 2025 will remove DSA support entirely. For now, if you absolutely must use them, you will need to rebuild [openssh](https://archlinux.org/packages/?name=openssh) while passing `--enable-dsa-keys` to `configure`.[\[4\]](https://marc.info/?l=openssh-unix-dev&m=171982945528949&w=2)

## No matching key exchange method found by OpenSSH 7.0

OpenSSH 7.0 deprecated the diffie-hellman-group1-sha1 key algorithm because it is weak and within theoretical range of the so-called Logjam attack (see <https://www.openssh.com/legacy.html>). If the key algorithm is needed for a particular host, ssh will produce an error message like this:

```
Unable to negotiate with 127.0.0.1: no matching key exchange method found.
Their offer: diffie-hellman-group1-sha1
```

The best resolution for these failures is to upgrade/configure the server to not use deprecated algorithms. If that is not possible, you can force the client to reenable the algorithm with the [client option](client-usage.md#configuration) `KexAlgorithms +diffie-hellman-group1-sha1`.

## tmux/screen session killed when disconnecting from SSH

> **The factual accuracy of this article or section is disputed.** **Reason:** The caveat must be solved because `logind` is used by default. (Discuss in [Talk:OpenSSH](https://wiki.archlinux.org/title/Talk:OpenSSH))

Paraphrased from [a unix stackexchange answer](https://unix.stackexchange.com/a/176292):

If your processes are killed at the end of the ssh session, it is possible that you are using socket activation. Your process is killed by [systemd](https://archlinux.org/packages/?name=systemd) when it notices that the SSH session process exited. In that case there are two solutions:

- Avoid using socket activation by migrating to `sshd.service` (recommended, see [#Socket activation](server-usage.md#socket-activation)), or
- Set `KillMode=process` in the `[Service]` section of `sshd@.service`.

Though not necessary, setting `KillMode=process` in `sshd.service` may also be useful as it avoids killing the SSH session process and its [screen](https://archlinux.org/packages/?name=screen) or [tmux](https://archlinux.org/packages/?name=tmux) process when the server is stopped or restarted.

Note the caveat that this may not work with `logind`.

## SSH session stops responding

SSH responds to [flow control commands](https://en.wikipedia.org/wiki/Software_flow_control) `XON` and `XOFF`. It will freeze/hang/stop responding when you hit `Ctrl+s`. Use `Ctrl+q` to resume your session.

## Broken pipe

If you attempt to create a connection which results in a `Broken pipe` response for `packet_write_wait`, you should reattempt the connection in debug mode and see if the output ends in error:

```
debug3: send packet: type 1
packet_write_wait: Connection to A.B.C.D port 22: Broken pipe
```

The `send packet` line above indicates that the reply packet was never received. So, it follows that this is a *QoS* issue. To decrease the likely-hood of a packet being dropped, set `IPQoS`:

`/etc/ssh/ssh_config`
```
Match all
    IPQoS reliability
```

The `reliability` (`0x04`) type-of-service should resolve the issue, as well as `0x00` and `throughput` (`0x08`).

## Terminate unresponsive SSH connection

If a client session is no longer responding and cannot be terminated by instructing the running program (e.g. [shell](../Command-line_shell.md)), you can still terminate the session by pressing `Enter`, `~` and `.` one after another in that order.

The `~` is a pseudo-terminal escape character (see [ssh(1) § ESCAPE CHARACTERS](https://man.archlinux.org/man/ssh.1#ESCAPE_CHARACTERS)), which can be added multiple times depending on the client session to terminate. For example, if you connected from A to B and then from B to C and the session from B to C freezes, you can terminate it by pressing `Enter` and typing `~~.`, which will leave you in a working session on B.

## WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!

If the client warns that the key of an ssh server has changed, you should verify that the newly offered key really belongs to the server operator via an authenticated (not necessarily encrypted) channel. Then remove the old key from the `known_hosts` file with `ssh-keygen -R $SSH_HOST` and accept the new key as if it was a new server.

## Connecting to a remote without the appropriate terminfo entry

When connecting to hosts that do not have a terminfo entry for your terminal, for example, when using a terminal emulator whose terminfo entry is not shipped with [ncurses](https://archlinux.org/packages/?name=ncurses) (e.g. [kitty](../Kitty.md) and [rxvt-unicode](../Rxvt-unicode.md)), or when connecting to hosts with a limited terminfo database (e.g. systems running [OpenWrt](https://en.wikipedia.org/wiki/OpenWrt)), various issues will occur with software that relies on [terminfo(5)](https://man.archlinux.org/man/terminfo.5).

A proper solution is to place the appropriate terminfo entry on the host. If that is not feasible, an alternative is to set `TERM` to a value that is both supported by the remote host and compatible with the terminal.

Since OpenSSH 8.7, a custom `TERM` environment variable can be passed to remote hosts with a simple configuration snippet:

`~/.ssh/config`
```
Host example.com
  SetEnv TERM=xterm-256color
```

## Connection through jump host fails with "bash: No such file or directory"

If you do not have the `SHELL` environment variable set to a full valid path (on the jump server), connection will fail with an error message simmilar to this one:

```
bash: No such file or directory
kex_exchange_identification: Connection closed by remote host
Connection closed by UNKNOWN port 65535
```

You can simply solve this by setting your `SHELL` to a full path name of a shell that will also be valid on the jump server or by setting a specific `SHELL` variable for each server in your `~/.ssh/config` file.

---
title: "Telnet"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Telnet"
license: "GFDL-1.3-or-later"
categories: ["Networking", "Commands"]
revision: 847900
updated: "2025-10-02"
---

# Telnet

**Related articles**

- [Secure Shell](Secure_Shell.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Telnet):

Telnet (short for "teletype network") is a client/server application protocol that provides access to virtual terminals of remote systems on local area networks or the Internet.

Today, telnet is rarely used due to security concerns and is often only used for legacy software and hardware, for information on how to mitigate the security issues see [#Security concerns](Telnet.md#security-concerns).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [inetutils](https://archlinux.org/packages/?name=inetutils) package which includes a telnet client, a telnet server with [systemd](Systemd.md) service and sockets.

To configure a telnet server with xinetd, [install](Help/Reading.md#installation-of-packages) [xinetd](https://aur.archlinux.org/packages/xinetd/) (AUR) as well.

## Configuration

To enable telnet server connections in systemd, [enable](Help/Reading.md#control-of-systemd-units) `telnet.socket` (if the telnet server should be started on every boot), and [start](Help/Reading.md#control-of-systemd-units) `telnet.socket` to test connectivity.

To enable telnet server connections in xinetd, edit `/etc/xinetd.d/telnet`, change `disable = yes` to `disable = no` and restart the xinetd service.

[Enable](Help/Reading.md#control-of-systemd-units) systemd xinetd service if you wish to start it at boot time.

### Testing the setup

Try opening a telnet connection to your server:

```
$ telnet localhost
```

Try a root login to see if your configuration permits it and the security implications that implies.

> **Tip:** If you receive junk codes from a remote telnet server sending non-ascii chars with a non-unicode encoding, you might want to try [luit](https://archlinux.org/packages/?name=luit) to solve this problem.

## Tips and tricks

### Security concerns

Telnet is a plain text protocol which does not support [TLS encryption](https://en.wikipedia.org/wiki/Transport_Layer_Security). Data can be easily intercepted and modified therefore should not be used on production servers, or to transmit sensitive data.

There are attempts to mitigate said security concerns, see [#Netkit](Telnet.md#netkit) and [#Tunneling](Telnet.md#tunneling) for mitigations.

#### Netkit

You can use [netkit-telnet-ssl](https://aur.archlinux.org/packages/netkit-telnet-ssl/) (AUR) which modifies the protocol to support [TLS encryption](https://en.wikipedia.org/wiki/Transport_Layer_Security).

#### Tunneling

You can use a [VPN](Category/Virtual_Private_Network.md) or [SSH](Secure_Shell.md) to create an encrypted tunnel for the telnet traffic between two devices, or networks.

> **Note:** The telnet traffic will only be encrypted while it is within the encrypted tunnel, ensure the network or device it is tunneled to is secure.

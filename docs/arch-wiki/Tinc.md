---
title: "tinc"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Tinc"
license: "GFDL-1.3-or-later"
categories: ["Virtual Private Network"]
revision: 825546
updated: "2025-01-19"
---

# tinc

> **This article or section needs expansion.** **Reason:** Explain (or link to) network basics, tun/tap devices, ... for a better understanding. Add explanation how to expand the configuration to add another host. (Discuss in [Talk:Tinc](https://wiki.archlinux.org/title/Talk:Tinc))

[tinc](https://tinc-vpn.org/) is a Virtual Private Network (VPN) daemon that uses tunnelling and encryption to create a secure private network between hosts on the Internet.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [tinc](https://archlinux.org/packages/?name=tinc) package.

## Configuring a private network

In this example, we will create a virtual private network *vpnname* between two hosts *alpha* and *beta*, where the former is the entry point for the latter, so that *beta* tries to connect to *alpha* on startup.

For each virtual private network you have to create a separate directory `/etc/tinc/vpnname`.

You can also start by copying the sample configuration

```
# cp -r /usr/share/tinc/examples/* /etc/tinc/vpnname
```

In /etc/tinc/*vpnname*/tinc.conf you specify the name of the hostmachine (which can differ from the actual hostname of the system) and the location of the tun/tap device.

### Configuration of alpha

`/etc/tinc/vpnname/tinc.conf`
```
Name = alpha
Device = /dev/net/tun
```

`/etc/tinc/vpnname/tinc-up`
```
#!/bin/sh
ip link set $INTERFACE up
ip addr add  192.168.0.1/24 dev $INTERFACE
```

`/etc/tinc/vpnname/tinc-down`
```
#!/bin/sh
ip addr del 192.168.0.1/24 dev $INTERFACE
ip link set $INTERFACE down
```

`tinc-up` and `tinc-down` need to be made [executable](Help/Reading.md#make-executable).

### Configuration of beta

`/etc/tinc/vpnname/tinc.conf`
```
Name = beta
Device = /dev/net/tun
ConnectTo = alpha
```

`/etc/tinc/vpnname/tinc-up`
```
#!/bin/sh
ip link set $INTERFACE up
ip addr add 192.168.0.2/24 dev $INTERFACE
```

`/etc/tinc/vpnname/tinc-down`
```
#!/bin/sh
ip addr del 192.168.0.2/24 dev $INTERFACE
ip link set $INTERFACE down
```

`tinc-up` and `tinc-down` need to be made [executable](Help/Reading.md#make-executable).

### Setting up the hosts

The configuration files for the different hosts are stored in /etc/tinc/*vpnname*/hosts/ directory. In this example we need the two files on each machine.

`/etc/tinc/vpnname/hosts/alpha`
```
Address = 10.0.0.1
Port = 655
Subnet = 192.168.0.1/32
```

`/etc/tinc/vpnname/hosts/beta`
```
Port = 655
Subnet = 192.168.0.2/32
```

After creating a file for each host, you have to generate a key pair using

```
# tincd -n vpnname -K
```

which creates the private key in /etc/tinc/*vpnname*/tinc.rsa_key.priv and the public key in the corresponding host-file.

In the last step you need to exchange the host configuration files, so that you have both alpha and beta in /etc/tinc/*vpnname*/hosts/ on each host.

## Starting a private network

After having created the appropriate configuration in `/etc/tinc/vpnname`, you can test the new private network with:

```
# tincd -n vpnname
```

If you want it at startup, you can [enable](Help/Reading.md#control-of-systemd-units) `tinc@vpnname.service`.

## Using TAP devices and bridges

Sometimes it is reasonable to use TAP devices instead of TUN devices. For example if you want to add the tinc device to an already existing bridge. Just add the "Mode" option to your tinc.conf.

Remember to do that on **every** host.

`/etc/tinc/vpnname/tinc.conf`
```
Name = node
Mode = switch
Device = /dev/net/tun
ConnectTo = other
```

Possible tinc-up/down files could look like that:

`/etc/tinc/vpnname/tinc-up`
```
#!/bin/sh
ip link set $INTERFACE up
brctl addif br0 $INTERFACE
```

`/etc/tinc/vpnname/tinc-down`
```
#!/bin/sh
brctl delif br0 $INTERFACE
ip link set $INTERFACE down
```

And finally [restart](Help/Reading.md#control-of-systemd-units) your tinc daemon: `tinc@vpnname.service`.

## Automatically Starting Tinc at boot

Tinc can be configured to automatically start at boot time using systemd units.

If you want to be able to start, stop or reload all of your networks at once, you have to [enable](Help/Reading.md#control-of-systemd-units) `tinc.service`

Then for each network that you want to automatically start, [enable](Help/Reading.md#control-of-systemd-units) it individually (e.g. `tinc@vpnname.service`, `tinc@another_vpnname.service`, etc...)

## Troubleshooting

### I have updated my system and now tinc will not start.

In case of a linux kernel update you have to either restart your system or reinstall the running kernel package.

### I'm running a custom kernel and tinc will not start.

Make sure you have [TUN/TAP support](OpenVPN.md#kernel-configuration) enabled.

## See also

- [tincd(8)](https://man.archlinux.org/man/tincd.8)
- [tinc documentation](https://tinc-vpn.org/docs/)

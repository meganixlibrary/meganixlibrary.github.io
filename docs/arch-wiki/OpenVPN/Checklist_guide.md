---
title: "OpenVPN/Checklist guide"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenVPN/Checklist_guide"
license: "GFDL-1.3-or-later"
aliases: ["OpenVPN Checklist Guide"]
categories: ["Virtual Private Network"]
revision: 814832
updated: "2024-08-20"
---

# OpenVPN/Checklist guide

This article summarizes the install process required for OpenVPN. See [OpenVPN](../OpenVPN.md) instead for a walkthrough.

## Install

[Install](../Help/Reading.md#installation-of-packages) the packages [openvpn](https://archlinux.org/packages/?name=openvpn) and [easy-rsa](https://archlinux.org/packages/?name=easy-rsa).

## Prepare data

- Copy `/etc/easy-rsa` to `/etc/openvpn/easy-rsa` and cd there
- Edit the `vars` file with the information you want. Read [Create a Public Key Infrastructure Using the easy-rsa Scripts](../Easy-RSA.md) for details.
- Clean up any previous keys:

```
# easyrsa clean-all
```

## Generate the certificates

> **This article or section is out of date.** **Reason:** The use of `pki/.rnd` as `RANDFILE` was removed in [EasyRSA 3.0.7](https://github.com/OpenVPN/easy-rsa/commit/37edb7d1d724571508b4c1c55c6d53f3f768adb3). (Discuss in [Talk:OpenVPN/Checklist guide](https://wiki.archlinux.org/title/Talk:OpenVPN/Checklist_guide))

- Create a seed for the CA creation

```
# dd if=/dev/urandom of=pki/.rnd bs=256 count=1 iflag=fullblock
```

- Create the "certificate authority" key

```
# easyrsa build-ca nopass
```

- Create certificate and private key for the server

```
# easyrsa build-server-full <server-name> nopass
```

- Create the Diffie-Hellman pem file for the server.

```
# easyrsa gen-dh
```

- Create a certificate for each client.

```
# easyrsa build-client-full <client-name> nopass
```

All certificates are stored in `pki` directory. If you mess up, you can start all over by doing a `easyrsa clean-all`

Copy to each client the `ca.crt`, and their respective crt and key files.

## Setting up the server

Create `/etc/openvpn/server/myvpnserver.conf` with a content like this:

`/etc/openvpn/server/myvpnserver.conf`
```
port <port>
proto tcp
dev tun0

ca /etc/openvpn/easy-rsa/pki/ca.crt
cert /etc/openvpn/easy-rsa/pki/issued/<server-name>.crt
key /etc/openvpn/easy-rsa/pki/private/<server-name>.key
dh /etc/openvpn/easy-rsa/pki/<your pem file>

server <desired base ip> 255.255.255.0
ifconfig-pool-persist ipp.txt
keepalive 10 120
comp-lzo
user nobody
group nobody
persist-key
persist-tun
status /var/log/openvpn-status.log
verb 3

log-append /var/log/openvpn
status /tmp/vpn.status 10
```

[Start](../Help/Reading.md#control-of-systemd-units) and optionally [enable](../Help/Reading.md#control-of-systemd-units) the service. In this example, it is `openvpn-server@myvpnserver.service`.

## Setting up the clients

Create a *.conf* file for each client like this:

`/etc/openvpn/client/a-client-conf-file.conf`
```
client
remote <server> <port>
dev tun0
proto tcp
resolv-retry infinite
nobind
persist-key
persist-tun
verb 2
ca ca.crt
cert <client crt file with full path>
key <client key file with full path>
comp-lzo
```

[Start](../Help/Reading.md#control-of-systemd-units) and optionally [enable](../Help/Reading.md#control-of-systemd-units) the service. In this example the unit is `openvpn-client@a-client-conf-file.service`.

## Troubleshooting

If the openvpn server can be started manually as root but not using systemd, you can try fixing the permissions:

```
# chown -R openvpn:network /etc/openvpn/*
```

---
title: "Trojan"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Trojan"
license: "GFDL-1.3-or-later"
categories: ["Proxy servers"]
revision: 847855
updated: "2025-10-02"
---

# Trojan

**Related articles**

- [Shadowsocks](Shadowsocks.md)
- [V2Ray](V2Ray.md)
- [WireGuard](WireGuard.md)

[Trojan](https://trojan-gfw.github.io/trojan/) is a proxy server, client and protocol, designed to bypass the [Great Firewall of China](https://en.wikipedia.org/wiki/Great_Firewall) by imitating HTTPS. Trojan claims to be unidentifiable.

> **Warning:** Trojan has not undergone proper degrees of security auditing. Use it with caution!

## Installation

[Install](Help/Reading.md#installation-of-packages) one of the following options:

- [trojan](https://archlinux.org/packages/?name=trojan) − the official Trojan implementation in C++, for which development has long been stalled.
- [trojan-go-git](https://aur.archlinux.org/packages/trojan-go-git/) (AUR) − Go implementation with features such as multiplexing, AEAD and routing based on destination IP.
- [trojan-r-git](https://aur.archlinux.org/packages/trojan-r-git/) (AUR) − Rust implementation with an emphasis on high performance and low memory usage.

## Configuration

Trojan cannot run without proper configuration. It uses [JSON](https://en.wikipedia.org/wiki/JSON) as its configuration format. All configuration work is done in `/etc/trojan/`. Detailed explanations of each field of the configuration file can be found [on the GitHub repository](https://trojan-gfw.github.io/trojan/config).

Examples of configuration files are at `/usr/share/doc/trojan/examples/`.

### TLS certificate

You will need to provide a [TLS](https://en.wikipedia.org/wiki/Transport_Layer_Security) certificate and private key for Trojan servers to work. You can either apply for a free certificate with some automation tools like [Acme.sh](Acme.sh.md) from [Let's Encrypt](https://letsencrypt.org/) or generate a self-signed one as shown in [OpenSSL#Generate a self-signed certificate](OpenSSL.md#generate-a-self-signed-certificate). Then, set the `cert`, `key`, and `key_password`(not necessarily) fields in the configuration file accordingly. Note that you should pin the certificate by setting `cert` on the client if you generate a self-signed certificate. Also, make sure that trojan on a server has enough permission to access the certificate and key file.

### TCP Fast Open

For [TCP Fast Open](https://en.wikipedia.org/wiki/TCP_Fast_Open) on servers to work, you will need to turn it on in your OS:

```
# echo 3 > /proc/sys/net/ipv4/tcp_fastopen
```

### Disguise

Trojan servers can be disguised as other services over TLS to prevent active probing. This can be done by, for example, running a [web server](List_of_applications/Internet/web-servers.md) with [nginx](Nginx.md) and pointing `remote_addr` and `remote_port` fields to the server address and port.

## Running

### systemd services

Trojan can be controlled with `trojan.service` and `trojan@.service`. For example, [start/enable](Help/Reading.md#control-of-systemd-units) the `trojan@conf.service` instance to run Trojan with the `/etc/trojan/conf.json` configuration file. Trojan can be similarly ran with `/etc/trojan/config.json` by [starting/enabling](Help/Reading.md#control-of-systemd-units) `trojan.service`.

### Manually

Trojan can also start in a shell, by running:

```
$ trojan /etc/trojan/config.json
```

You can replace `/etc/trojan/config.json` with any other configuration files. Note that Trojan outputs its log to [stderr](https://en.wikipedia.org/wiki/Standard_streams#Standard_error_.28stderr.29), so you will have to redirect it to a file if you want to keep the log.

## See also

[GitHub Project](https://github.com/trojan-gfw/trojan)

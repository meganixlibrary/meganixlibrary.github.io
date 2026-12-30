---
title: "Shadowsocks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Shadowsocks"
license: "GFDL-1.3-or-later"
categories: ["Proxy servers"]
revision: 877524
updated: "2026-06-01"
---

# Shadowsocks

> **This article or section needs expansion.** **Reason:** See [zh-hans:Shadowsocks#为其它程序配置代理](https://wiki.archlinuxcn.org/wiki/Shadowsocks#%E4%B8%BA%E5%85%B6%E5%AE%83%E7%A8%8B%E5%BA%8F%E9%85%8D%E7%BD%AE%E4%BB%A3%E7%90%86). (Discuss in [Talk:Shadowsocks](https://wiki.archlinux.org/title/Talk:Shadowsocks))

**Related articles**

- [Trojan](Trojan.md)

[Shadowsocks](https://shadowsocks.org/) is a lightweight proxy. It is based on the [SOCKS5](https://en.wikipedia.org/wiki/SOCKS5) protocol, but additionally uses encryption, which improves security and helps to bypass firewalls.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [shadowsocks-rust](https://archlinux.org/packages/?name=shadowsocks-rust) package.

### Alternative implementations

- [shadowsocks-go](https://aur.archlinux.org/packages/shadowsocks-go/) (AUR) — written in Go.
- [shadowsocks-git](https://aur.archlinux.org/packages/shadowsocks-git/) (AUR) — written in Python. No longer in development.
- [shadowsocks-libev-static](https://aur.archlinux.org/packages/shadowsocks-libev-static/) (AUR) — written in C. No longer in development.
- [go-shadowsocks2](https://aur.archlinux.org/packages/go-shadowsocks2/) (AUR) — written in Go. No longer in development.

## Configuration

Shadowsocks configuration is done with a JSON formatted file. See [Configuration via Config File](https://github.com/shadowsocks/shadowsocks/wiki/Configuration-via-Config-File).

> **Tip:**
> - To specify multiple server IPs, the following syntax can be used `"server":["1.1.1.1","2.2.2.2"],`.
> - To find out the fastest method running on your machine, you can benchmark with the script [iperf.sh](https://raw.githubusercontent.com/shadowsocks/shadowsocks-libev/0437e05aa8ec7f36f1eeb8c366dfd2b2b3b0288b/scripts/iperf.sh).

## Usage

### Client

> **Warning:** The [udns](https://archlinux.org/packages/?name=udns) package is used as a stub resolver for DNS. In order to prevent DNS request leaking of client applications (like browsers), further applications must be employed. For example, [privoxy](Privoxy.md) or a full DNS resolver on the client. [\[1\]](https://github.com/shadowsocks/shadowsocks-libev/issues/1542) [\[2\]](https://github.com/shadowsocks/shadowsocks-libev/issues/1641)

#### From the command line

The client is started with the `ss-local` (*shadowsocks-libev*) or `sslocal` (*shadowsocks*, *shadowsocks-rust*) command, see [sslocal(1)](https://man.archlinux.org/man/sslocal.1) for details:

```
sslocal -b 127.0.0.1:1080 --server-url ss://
```

Or via config file:

```
sslocal -c config.json
```

`config.json`
```
{
 "remarks": "Server name",
 "server": "111.111.111.111",
 "server_port": 804,
 "local_port": 1080,
 "method": "chacha20-ietf-poly1305",
 "password": "server_password"
}
```

#### Daemon management

The Shadowsocks client can be controlled with an instance of `shadowsocks@.service` (*shadowsocks*) or `shadowsocks-libev@.service` (*shadowsocks-libev*) through [systemctl](Systemd.md#basic-systemctl-usage). To use the configuration file `/etc/shadowsocks/config.json`, [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `shadowsocks-libev-server@config.service` or `shadowsocks-server@config.service`.

You may also be interested in running an instance of `shadowsocks@` or `shadowsocks-libev@` [after the network is up](Systemd.md#running-services-after-the-network-is-up).

### Server

#### From the command line

The server is started with the `ss-server` (*shadowsocks-libev*) or `ssserver` (*shadowsocks*, *shadowserver-rust*) command, see the [ssserver(1)](https://man.archlinux.org/man/ssserver.1) manual.

#### Daemon management

The Shadowsocks server can be controlled with an instance of `shadowsocks-rust-server@.service` (*shadowsocks-rust*) or `shadowsocks-server@.service` (*shadowsocks*). To use the configuration file `/etc/shadowsocks/config.json`, [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `shadowsocks-rust-server@config.service` or `shadowsocks-server@config.service`.

To bind Shadowsocks to a privileged port (less than `1024`), the server should be started as user root:

`/etc/systemd/system/shadowsocks-server@.service.d/start-as-root.conf`
```
[Service]
User=root
```

## Tips and tricks

### Performance optimization

- Use common ports such as `443`. The [Great Firewall](https://en.wikipedia.org/wiki/Great_Firewall) checks relatively few commonly used ports to reduce stress.
- [Enable TCP Fast Open](Sysctl.md#enable-tcp-fast-open).
- [Enable BBR](Sysctl.md#enable-bbr).
- Optimize kernel parameters, see [Optimizing Shadowsocks](https://github.com/shadowsocks/shadowsocks/wiki/Optimizing-Shadowsocks).

### Encryption

See [AEAD-2022 Ciphers](https://shadowsocks.org/doc/sip022.html).

## See also

- [Shadowsocks Home Page](https://shadowsocks.org/)
- [GitHub project (shadowsocks)](https://github.com/shadowsocks/shadowsocks)
- [GitHub project (shadowsocks-rust)](https://github.com/shadowsocks/shadowsocks-rust)
- [GitHub project (shadowsocks-libev)](https://github.com/shadowsocks/shadowsocks-libev)
- [Python package](https://pypi.python.org/pypi/shadowsocks)
- [GitHub wiki](https://github.com/shadowsocks/shadowsocks/wiki) (some suggestions for optimization)

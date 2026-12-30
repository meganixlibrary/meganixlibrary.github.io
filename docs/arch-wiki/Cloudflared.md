---
title: "Cloudflared"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Cloudflared"
license: "GFDL-1.3-or-later"
categories: ["Domain Name System"]
revision: 864740
updated: "2026-02-09"
---

# Cloudflared

> **This article or section is out of date.** **Reason:** The cloudflared proxy-dns command has been removed. See [this post](https://developers.cloudflare.com/changelog/2025-11-11-cloudflared-proxy-dns/). (Discuss in [Talk:Cloudflared](https://wiki.archlinux.org/title/Talk:Cloudflared))

[Cloudflared](https://developers.cloudflare.com/1.1.1.1/dns-over-https/cloudflared-proxy/) may be used to run a local [DNS over HTTPS](Domain_name_resolution.md#privacy-and-security) server (DoH), i.e., a stub resolver.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [cloudflared](https://archlinux.org/packages/?name=cloudflared) package.

## Usage

Run `cloudflared proxy-dns` to run a DNS over HTTPS proxy server.

Use the `--address` and `--port` options to specify the address and port cloudflared listens to. They default to `localhost` and `53` respectively. For a list of available command line options, see [here](https://fig.io/manual/cloudflared/proxy-dns).

You can create a systemd [service file](Systemd.md#writing-unit-files), for example:

`/etc/systemd/system/cloudflared.service`
```
[Unit]
Description=DNS over HTTPS proxy client
Wants=network-online.target nss-lookup.target
Before=nss-lookup.target

[Service]
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
DynamicUser=yes
ExecStart=/usr/bin/cloudflared proxy-dns --port 54

[Install]
WantedBy=multi-user.target
```

> **Note:** The extra package does not provide a service file. See [archlinux/packaging/packages/cloudflared#1](https://gitlab.archlinux.org/archlinux/packaging/packages/cloudflared/-/issues/1).

After starting the service, you can test that it works by using [drill(1)](https://man.archlinux.org/man/drill.1) (provided by the [ldns](https://archlinux.org/packages/?name=ldns) package):

```
$ drill archlinux.org @127.0.0.1 -p 54
```

## Checking

Use [1.1.1.1/help](https://1.1.1.1/help) to check if browser is using *Cloudflare DoH*.

## Endpoints

By default cloudflared uses `https://1.1.1.1/dns-query` and `https://1.0.0.1/dns-query`, i.e. [Cloudflare's DNS over HTTPS servers](https://en.wikipedia.org/wiki/1.1.1.1), as upstream endpoint URLs.

You can specify different upstream endpoint URLs with the `--upstream` option.

> **Note:** Choose a DNS resolver you trust. See [Domain name resolution#Third-party DNS services](Domain_name_resolution.md#third-party-dns-services).

## See also

- [Official guide](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/dns-over-https-client/)
- [Command line options](https://fig.io/manual/cloudflared/proxy-dns)
- [Running a DNS over HTTPS Client - Cloudflare Resolver](https://developers.cloudflare.com/1.1.1.1/dns-over-https/cloudflared-proxy/)
- [Introducing 1.1.1.1 for families](https://blog.cloudflare.com/introducing-1-1-1-1-for-families/)

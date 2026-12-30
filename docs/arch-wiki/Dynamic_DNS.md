---
title: "Dynamic DNS"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dynamic_DNS"
license: "GFDL-1.3-or-later"
aliases: ["Dyndns"]
categories: ["Domain Name System"]
revision: 871271
updated: "2026-04-15"
---

# Dynamic DNS

According to [Wikipedia](https://en.wikipedia.org/wiki/Dynamic_DNS):

**Dynamic DNS** (**DDNS** or **DynDNS**) is a method of automatically updating a [name server](https://en.wikipedia.org/wiki/name_server) in the [Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) (DNS), often in real time, with the active DDNS configuration of its configured hostnames, addresses or other information.

The term is used to describe two different concepts. The first is "dynamic DNS updating" which refers to systems that are used to update traditional DNS records without manual editing. These mechanisms are explained in [RFC 2136](https://tools.ietf.org/html/rfc2136), and use the [TSIG](https://en.wikipedia.org/wiki/TSIG) mechanism to provide security. The second kind of dynamic DNS permits lightweight and immediate updates often using an update client, which do not use the RFC2136 standard for updating DNS records. These clients provide a persistent addressing method for devices that change their location, configuration or [IP address](https://en.wikipedia.org/wiki/IP_address) frequently.

For RFC2136 there is [nsupdate(1)](https://man.archlinux.org/man/nsupdate.1) from [bind](https://archlinux.org/packages/?name=bind). For dynamic DNS services there are several packages available, see [#Update clients](Dynamic_DNS.md#update-clients).

## Router

If the device needing DDNS sits behind a router, you should first check if the router itself can update any DDNS services. Although the selection of services may be limited, there are several advantages to using the router: it will probably be easier to set up, will require little to no maintenance, and will have no downtime (if the router is down you will not have Internet anyway).

## Update clients

Note that some dynamic DNS providers do not require a dedicated client and can be updated with [cURL](CURL.md).

### Multi-service clients

- **[ddclient](Dynamic_DNS.md#ddclient)** — Update dynamic DNS entries for accounts on many dynamic DNS services.
  <https://github.com/ddclient/ddclient> || [ddclient](https://archlinux.org/packages/?name=ddclient)

- **inadyn** — Dynamic DNS client with SSL/TLS support.
  <https://troglobit.com/projects/inadyn/> || [inadyn](https://aur.archlinux.org/packages/inadyn/) (AUR)

- **inadyn-mt** — A small and simple dynamic DNS client based on inadyn.
  <https://inadyn-mt.sourceforge.net/> || [inadyn-mt](https://aur.archlinux.org/packages/inadyn-mt/) (AUR)

- **ndyndns** — Supports DynDNS and Namecheap.
  <https://github.com/niklata/ndyndns> || [ndyndns](https://aur.archlinux.org/packages/ndyndns/) (AUR)

### Single-service clients

- **duckdns** — Update your DuckDNS.org entries from your computer with systemd.
  <https://www.duckdns.org/> || [duckdns](https://aur.archlinux.org/packages/duckdns/) (AUR), [duckdns-ipv6](https://aur.archlinux.org/packages/duckdns-ipv6/) (AUR)

- **hetzner_ddns** — Dynamic DNS daemon for Hetzner DNS
  <https://github.com/filiparag/hetzner_ddns> || [hetzner_ddns](https://aur.archlinux.org/packages/hetzner_ddns/) (AUR)

- **noip** — Dynamic DNS Client Updater for no-ip.com services.
  <https://www.no-ip.com/downloads.php?page=linux> || [noip](https://aur.archlinux.org/packages/noip/) (AUR)

### ddclient

[ddclient](https://archlinux.org/packages/?name=ddclient) is compatible with many DDNS services and is the recommended tool for updating DDNS if your [router](Dynamic_DNS.md#router) is not an option. It includes [systemd](Systemd.md) support.

After installing, edit the configuration file `/etc/ddclient/ddclient.conf` to set up your DDNS provider (it includes many examples). Then [enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) `ddclient.service`.

The configuration can be tested by running `ddclient` in the foreground:

```
# ddclient --foreground --debug --verbose
```

Some of the compatible services are listed below, but you can also check the [examples](https://sourceforge.net/p/ddclient/code/HEAD/tree/trunk/sample-etc_ddclient.conf) and [protocols](https://sourceforge.net/p/ddclient/wiki/protocols/) for more.

**ddclient compatible services**

| Service | Configuration notes |
|---|---|
| **[Now-DNS](https://now-dns.com/)** | [example](https://now-dns.com/client/ddclient.conf) |
| **[ChangeIP](https://www.changeip.com/)** | [example](https://sourceforge.net/p/ddclient/wiki/protocols/#changeip) |
| **[Duck DNS](https://www.duckdns.org/)** | [example](https://sourceforge.net/p/ddclient/wiki/protocols/#duckdns) |
| **[FreeDNS](https://freedns.afraid.org/)** | [example](https://freedns.afraid.org/scripts/freedns.clients.php) |
| **[No-IP](https://www.noip.com/)** | Use protocol `noip`, server `dynupdate.no-ip.com` |
| **[nsupdate.info](https://www.nsupdate.info/)** | Use protocol `dyndns2` |
| **[Dyn DNS](https://dyn.com/dns/)** | [example](https://sourceforge.net/p/ddclient/wiki/protocols/#dyndns2) |
| **[Namecheap](https://www.namecheap.com/)** | [example](https://sourceforge.net/p/ddclient/wiki/protocols/#namecheap) |
| **[Dynu](https://www.dynu.com/)** | [example](https://www.dynu.com/DynamicDNS/IPUpdateClient/DDClient) |

> **Note:** Free users of no-ip are required to manually confirm their domain(s) every 30 days. Domain confirmation is not required for Enhanced users though. More info at [Why is My Hostname Pending Deletion?](https://www.noip.com/support/knowledgebase/why-is-my-hostname-pending-deletion/)

#### Use an external website to determine IP address

If ddclient is unable to detect your IP address, you can configure ddclient to fetch your IP from an external webpage such as [checkip.dyndns.org](http://checkip.dyndns.org/). This address is used by default when `use=web` is specified. It is also recommended to increase the check interval to avoid frequent requests to the IP check service:

`/etc/ddclient/ddclient.conf`
```
daemon=900
# obtain IP address from web status page
use=web
```

An alternative IP check service can be specified with the `web` key:

`/etc/ddclient/ddclient.conf`
```
daemon=900
# obtain IP address from web status page
use=web, web=myonlineportal.net/checkip
```

#### Use a local script to determine IPv6 address

ddclient often gets the wrong IPv6 address or none at all, but instead of an external website the IPv6 address can be determined locally. This script can be used:

`/usr/local/bin/get-ip`
```
#!/bin/sh
ip -6 -o addr show scope global | awk -F '[ \t]+|/' '$4 ~ /^[23]/ {print $4}'
```

Make the script [executable](Help/Reading.md#make-executable) and tell ddclient to use it:

`/etc/ddclient/ddclient.conf`
```
# obtain IP address from script
usev6=cmdv6,cmdv6='/usr/local/bin/get-ip'
```

#### Use UPnP or NAT-PMP to determine external IPv4 address

If your router supports UPnP, [install](Help/Reading.md#installation-of-packages) [miniupnpc](https://archlinux.org/packages/?name=miniupnpc) and use the *external-ip* utility:

`/etc/ddclient/ddclient.conf`
```
# obtain IP address from script
usev4=cmdv4,cmdv4='/usr/bin/external-ip'
```

For NAT-PMP, install [libnatpmp](https://archlinux.org/packages/?name=libnatpmp) and create a script wrapping the `natpmpc` output.

`/usr/local/bin/get-ip`
```
#!/bin/sh
natpmpc | grep -oP 'Public IP address : \K\S+'
```

Make the script [executable](Help/Reading.md#make-executable) and tell ddclient to use it:

`/etc/ddclient/ddclient.conf`
```
# obtain IP address from script
usev4=cmdv4,cmdv4='/usr/local/bin/get-ip'
```

## Other providers

Other DDNS providers are not compatible with [ddclient](Dynamic_DNS.md#ddclient) so updating your IP with them may require a special tool or some custom scripting. Remember that if the service allows you to update your IP using the command line, you can automate the process using tools such as [cron](Cron.md) or [systemd/Timers](Systemd/Timers.md).

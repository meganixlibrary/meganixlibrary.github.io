---
title: "Domain name resolution"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Domain_name_resolution"
license: "GFDL-1.3-or-later"
aliases: ["/etc/hosts", "/etc/resolv.conf", "DNS", "Domain Name System", "Resolv.conf"]
categories: ["Domain Name System", "Network configuration"]
revision: 877395
updated: "2026-05-31"
---

# Domain name resolution

**Related articles**

- [Network configuration](Network_configuration.md)
- [DNS over HTTPS servers](DNS_over_HTTPS_servers.md)

In general, a [domain name](https://en.wikipedia.org/wiki/Domain_name) represents an IP address and is associated to it in the [Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) (DNS). This article explains how to configure domain name resolution and resolve domain names.

## Name Service Switch

> **This article or section needs expansion.** **Reason:** Mention [nss-mdns](https://archlinux.org/packages/?name=nss-mdns), [nss-tls-git](https://aur.archlinux.org/packages/nss-tls-git/) (AUR) and others. (Discuss in [Talk:Domain name resolution](https://wiki.archlinux.org/title/Talk:Domain_name_resolution))

The [Name Service Switch](https://en.wikipedia.org/wiki/Name_Service_Switch) (NSS) facility is part of the GNU C Library ([glibc](https://archlinux.org/packages/?name=glibc)) and backs the [getaddrinfo(3)](https://man.archlinux.org/man/getaddrinfo.3) API, used to resolve domain names. NSS allows system databases to be provided by separate services, whose search order can be configured by the administrator in [nsswitch.conf(5)](https://man.archlinux.org/man/nsswitch.conf.5). The database responsible for domain name resolution is the *hosts* database, for which glibc offers the following services:

- *files*: reads the `/etc/hosts` file, see [hosts(5)](https://man.archlinux.org/man/hosts.5)
- *dns*: the [glibc resolver](Domain_name_resolution.md#glibc-resolver) which reads `/etc/resolv.conf`, see [resolv.conf(5)](https://man.archlinux.org/man/resolv.conf.5)

[systemd](Systemd.md) provides three NSS services for hostname resolution:

- [nss-resolve(8)](https://man.archlinux.org/man/nss-resolve.8) — a caching DNS stub resolver, described in [systemd-resolved](Systemd-resolved.md)
- [nss-myhostname(8)](https://man.archlinux.org/man/nss-myhostname.8) — provides local hostname resolution without having to edit `/etc/hosts`
- [nss-mymachines(8)](https://man.archlinux.org/man/nss-mymachines.8) — provides hostname resolution for the names of local [systemd-machined(8)](https://man.archlinux.org/man/systemd-machined.8) containers

### Resolve a domain name using NSS

NSS databases can be queried with [getent(1)](https://man.archlinux.org/man/getent.1). A domain name can be resolved through NSS using:

```
$ getent ahosts domain_name
```

> **Note:** While most programs resolve domain names using NSS, some may read `/etc/resolv.conf` and/or `/etc/hosts` directly. See [Network configuration#local hostname is resolved over the network](Network_configuration.md#local-hostname-is-resolved-over-the-network).

## Glibc resolver

The glibc resolver reads `/etc/resolv.conf` for every resolution to determine the nameservers and options to use.

[resolv.conf(5)](https://man.archlinux.org/man/resolv.conf.5) lists nameservers together with some configuration options. Nameservers listed first are tried first, up to three nameservers may be listed. Lines starting with a number sign (`#`) are ignored.

> **Note:** The glibc resolver does not cache queries. To improve query lookup time you can set up a caching resolver. The glibc resolver also can not validate DNSSEC. A DNSSEC validating resolver is required for that. See [#DNS servers](Domain_name_resolution.md#dns-servers) for more information.

### Overwriting of /etc/resolv.conf

[Network managers](Network_configuration.md#network-managers) tend to overwrite `/etc/resolv.conf`, for specifics see the corresponding section:

- [dhcpcd#/etc/resolv.conf](Dhcpcd.md#etcresolvconf)
- [Netctl#/etc/resolv.conf](Netctl.md#etcresolvconf)
- [NetworkManager#/etc/resolv.conf](NetworkManager/configuration.md#etcresolvconf)
- [ConnMan#/etc/resolv.conf](ConnMan.md#etcresolvconf)

To prevent programs from overwriting `/etc/resolv.conf`, it is also possible to write-protect it by setting the immutable [file attribute](File_permissions_and_attributes.md#file-attributes):

```
# chattr +i /etc/resolv.conf
```

> **Tip:** If you want multiple processes to write to `/etc/resolv.conf`, you can use [resolvconf](Openresolv.md).

#### Alternative using nmcli

> **This article or section is a candidate for merging with [NetworkManager#/etc/resolv.conf](NetworkManager/configuration.md#etcresolvconf).** **Notes:** NetworkManager has a dedicated section for this topic. (Discuss in [Talk:Domain name resolution](https://wiki.archlinux.org/title/Talk:Domain_name_resolution))

If you use [NetworkManager](NetworkManager.md), [nmcli(1)](https://man.archlinux.org/man/nmcli.1) can be used to set persistent options for `/etc/resolv.conf`. Change "Wired" to the name of your connection. Example:

```
# nmcli con mod Wired +ipv4.dns-options 'rotate,single-request,timeout:1'
```

For more options have a look at the man pages of [nmcli(1)](https://man.archlinux.org/man/nmcli.1), [nm-settings-nmcli(5)](https://man.archlinux.org/man/nm-settings-nmcli.5) and [resolv.conf(5)](https://man.archlinux.org/man/resolv.conf.5).

### Limit lookup time

If you are confronted with a very long hostname lookup (may it be in [pacman](https://wiki.archlinux.org/title/Pacman) or while browsing), it often helps to define a small timeout after which an alternative nameserver is used. To do so, put the following in `/etc/resolv.conf`.

`/etc/resolv.conf`
```
options timeout:1
```

### Hostname lookup delayed with IPv6

If you experience a 5 second delay when resolving hostnames it might be due to a DNS-server/Firewall misbehaving and only giving one reply to a parallel A and AAAA request.[\[1\]](https://udrepper.livejournal.com/20948.html) You can fix that by setting the following option in `/etc/resolv.conf`:

`/etc/resolv.conf`
```
options single-request
```

### Local domain names

To be able to use the hostname of local machine names without the fully qualified domain name, add a line to `/etc/resolv.conf` with the local domain such as:

`/etc/resolv.conf`
```
search example.org
```

That way you can refer to local hosts such as `mainmachine1.example.org` as simply `mainmachine1` when using the *ssh* command, but the [drill](Domain_name_resolution.md#lookup-utilities) command still requires the fully qualified domain names in order to perform lookups.

## Lookup utilities

To query specific DNS servers and DNS/[DNSSEC](DNSSEC.md) records you can use dedicated DNS lookup utilities or those shipped with DNS servers. These tools implement DNS themselves and do not use [NSS](Domain_name_resolution.md#name-service-switch).

- **[drill(1)](https://man.archlinux.org/man/drill.1)** — A tool designed to retrieve information out of the DNS. It only supports unencrypted DNS.
  <https://nlnetlabs.nl/projects/ldns/> || [ldns](https://archlinux.org/packages/?name=ldns)

  For example, to query a specific nameserver with *drill* for the TXT records of a domain:
  ```
  $ drill domain @nameserver TXT
  ```

  Unless a DNS server is specified, *drill* will use the nameservers defined in `/etc/resolv.conf`.

- **[adig(1)](https://man.archlinux.org/man/adig.1)** — Send queries to DNS servers about name and print received information.
  <https://c-ares.org/> || [c-ares](https://archlinux.org/packages/?name=c-ares)

- **dnsi** — A command line tool to investigate various aspects of the DNS.
  <https://github.com/NLnetLabs/dnsi> || [dnsi](https://aur.archlinux.org/packages/dnsi/) (AUR)

- **dnslookup** — A simple command line utility to make DNS lookups. Supports all known DNS protocols.
  <https://github.com/ameshkov/dnslookup> || [dnslookup](https://aur.archlinux.org/packages/dnslookup/) (AUR)

- **[dog(1)](https://man.archlinux.org/man/dog.1)** — A command-line DNS client like dig.
  <https://github.com/ogham/dog> || [dog](https://archlinux.org/packages/?name=dog)

- **doggo** — Command-line DNS client for humans.
  <https://github.com/mr-karan/doggo> || [doggo](https://archlinux.org/packages/?name=doggo)

- **q** — A tiny command line DNS client.
  <https://github.com/natesales/q> || [q-dns](https://aur.archlinux.org/packages/q-dns/) (AUR)

Some DNS server packages ship with DNS lookup utilities that can be used without running the DNS server:

- [knot](https://archlinux.org/packages/?name=knot) provides [khost(1)](https://man.archlinux.org/man/khost.1) and [kdig(1)](https://man.archlinux.org/man/kdig.1).
- [unbound](https://archlinux.org/packages/?name=unbound) provides [unbound-host(1)](https://man.archlinux.org/man/unbound-host.1).
- [bind](https://archlinux.org/packages/?name=bind) provides [dig(1)](https://man.archlinux.org/man/dig.1), [host(1)](https://man.archlinux.org/man/host.1) and [nslookup(1)](https://man.archlinux.org/man/nslookup.1).
- [powerdns](https://archlinux.org/packages/?name=powerdns) provides [sdig(1)](https://man.archlinux.org/man/sdig.1).

> **Tip:** [systemd-resolved](Systemd-resolved.md) has [resolvectl(1)](https://man.archlinux.org/man/resolvectl.1), which provides a `query` sub-command for DNS lookup. It can only be used with *systemd-resolved*.

## Resolver performance

The Glibc resolver does not cache queries. To implement local caching, use [systemd-resolved](Systemd-resolved.md) or set up a local caching [DNS server](Domain_name_resolution.md#dns-servers) and use it as the name server by setting `127.0.0.1` and `::1` as the name servers in `/etc/resolv.conf` or in `/etc/resolvconf.conf` if using [openresolv](Openresolv.md).

> **Tip:**
> - The *drill*, *dig* and *kdig* [lookup utilities](Domain_name_resolution.md#lookup-utilities) report the query time.
> - A router usually sets its own caching resolver as the network's DNS server thus providing DNS cache for the whole network.
> - If it takes too long to switch to the next DNS server you can try [decreasing the timeout](Domain_name_resolution.md#limit-lookup-time).

## Privacy and security

> **This article or section needs expansion.** **Reason:** Document DNS filtering, a.k.a. [DNS sinkholing](https://en.wikipedia.org/wiki/DNS_sinkhole). Link to [Unbound#Domain blacklisting](Unbound.md#domain-blacklisting) and [dnsmasq#Domain blocklisting](Dnsmasq.md#domain-blocklisting) as examples. (Discuss in [Talk:Domain name resolution](https://wiki.archlinux.org/title/Talk:Domain_name_resolution))

The [DNS protocol](https://en.wikipedia.org/wiki/Domain_Name_System#Conventional:_DNS_over_UDP_and_TCP_ports_53_.28Do53.29) (Do53) is unencrypted and does not account for confidentiality, integrity or authentication, so if you use an untrusted network or a malicious ISP, your DNS queries can be eavesdropped and the responses [manipulated](https://en.wikipedia.org/wiki/Man-in-the-middle_attack). Furthermore, DNS servers can conduct [DNS hijacking](https://en.wikipedia.org/wiki/DNS_hijacking).

You need to trust your DNS server to treat your queries confidentially. DNS servers are provided by ISPs and [third-parties](Domain_name_resolution.md#third-party-dns-services). Alternatively you can run your own [recursive name server](Domain_name_resolution.md#dns-servers) (a.k.a. recursive resolver, a.k.a. DNS recursor), which however takes more effort. If you use a [DHCP](Network_configuration.md#network-managers) client in untrusted networks, be sure to set static name servers to avoid using and being subject to arbitrary DNS servers, or alternatively, use a [VPN](Category/Virtual_Private_Network.md) to connect to a secure network and use its DNS servers. To secure your communication with a remote DNS server you can use an encrypted protocol, provided that both the upstream server and your [local resolver](Domain_name_resolution.md#dns-servers) support the protocol. Common encrypted DNS protocols are:

- [DNS over TLS](https://en.wikipedia.org/wiki/DNS_over_TLS) (DoT)—[RFC 7858](https://tools.ietf.org/html/rfc7858),
- [DNS over HTTPS](https://en.wikipedia.org/wiki/DNS_over_HTTPS) (DoH)—[RFC 8484](https://tools.ietf.org/html/rfc8484),
- [DNS over QUIC](https://en.wikipedia.org/wiki/DNS_over_QUIC) (DoQ)—[RFC 9250](https://tools.ietf.org/html/rfc9250),
- [DNSCrypt](https://en.wikipedia.org/wiki/DNSCrypt).

To verify that responses are actually from [authoritative name servers](https://en.wikipedia.org/wiki/Authoritative_name_server), you can validate [DNSSEC](DNSSEC.md), provided that both the upstream server(s) and your local resolver support it.

### TLS Server Name Indication

Although one may use an encrypted DNS resolver, a TLS connection still leaks the domain names in the [Server Name Indication](https://en.wikipedia.org/wiki/Server_Name_Indication) (SNI) when requesting the domain certificate. This leak can be checked using the [Wireshark](Wireshark.md) filter `tls.handshake.extensions_server_name_len > 0`, or using the following *tshark* command:

```
# tshark -p -Tfields -e tls.handshake.extensions_server_name -Y 'tls.handshake.extensions_server_name_len>0'
```

A proposed solution is to use the [Encrypted Client Hello (ECH)](https://en.wikipedia.org/wiki/Server_Name_Indication#Encrypted_Client_Hello), a TLS 1.3 protocol extension.

### Application-level DNS

Be aware that some client software, such as major web browsers[\[2\]](https://support.mozilla.org/en-US/kb/firefox-dns-over-https)[\[3\]](https://www.chromium.org/developers/dns-over-https), are starting to implement DNS over HTTPS. While the encryption of queries may often be seen as a bonus, it also means the software sidetracks queries around the system resolver configuration.[\[4\]](https://blog.powerdns.com/2019/09/25/centralised-doh-is-bad-for-privacy-in-2019-and-beyond/)

[Firefox](Firefox.md) provides [configuration options](https://support.mozilla.org/en-US/kb/firefox-dns-over-https#w_manually-enabling-and-disabling-dns-over-https) to enable or disable DNS over HTTPS and select a DNS server. Mozilla has setup a [Trusted Recursive Resolver (TRR)](Firefox/Privacy.md#disableenforce-trusted-recursive-resolver) programme with transparency information on their default providers. It is notable that Firefox supports and automatically enables the Encrypted Client Hello (ECH) for TRR providers, see [Firefox/Privacy#Encrypted Client Hello](Firefox/Privacy.md#encrypted-client-hello).

[Chromium](Chromium.md) will examine the user's system resolver and enable DNS over HTTPS if the system resolver addresses are known to also provide DNS over HTTPS. See [this blog post](https://blog.chromium.org/2020/05/a-safer-and-more-private-browsing-DoH.html) for more information and how DNS over HTTPS can be disabled.

Mozilla [has proposed](https://support.mozilla.org/en-US/kb/configuring-networks-disable-dns-over-https) universally disabling application-level DNS if the system resolver cannot resolve the domain `use-application-dns.net`. Currently, this is only implemented in Firefox.

### Oblivious DNS over HTTPS

Oblivious DNS over HTTPS (ODoH)—[RFC 9230](https://tools.ietf.org/html/rfc9230)—is a system which addresses a number of DNS privacy concerns. See [Cloudflare's article](https://blog.cloudflare.com/oblivious-dns/) for more information. It added DNS over HTTPS to the academic [Oblivious DNS](https://en.wikipedia.org/wiki/DNS_over_HTTPS#Oblivious_DNS_over_HTTPS) design. See the [Improving the privacy of DNS and DoH with oblivion](https://blog.apnic.net/2020/12/16/improving-the-privacy-of-dns-and-doh-with-oblivion/) article for a discussion of the differences.

### Recursive resolver

> **This article or section needs expansion.** **Reason:** Explain [QNAME minimization](https://www.isc.org/blogs/qname-minimization-and-privacy/). (Discuss in [Talk:Domain name resolution](https://wiki.archlinux.org/title/Talk:Domain_name_resolution))

Communication between recursive resolvers and root servers is not encrypted and the root server operators [are against implementing it](https://root-servers.org/media/news/Statement_on_DNS_Encryption.pdf). For encrypted communication with authoritative servers there is the experimental [RFC 9539](https://tools.ietf.org/html/rfc9539) which allows the opportunistic use of DNS over TLS and DNS over QUIC.

## Third-party DNS services

> **Note:**
> - Before using a third-party DNS service, check its privacy policy for information on how user data is handled. User data has value and can be sold to other parties.
> - It is highly advised to use an [encrypted protocol](Domain_name_resolution.md#privacy-and-security) when connecting to third-party DNS services.

There are various third-party DNS services. Wikipedia has a list of ["notable" public DNS service operators](https://en.wikipedia.org/wiki/Public_recursive_name_server#Notable_public_DNS_service_operators) while the curl project's wiki has a more extensive list of [publicly available DNS over HTTPS servers](https://github.com/curl/curl/wiki/DNS-over-HTTPS#publicly-available-servers) (a lot of which also support DNS over TLS). The [systemd](https://archlinux.org/packages/?name=systemd) package [configures fallback](https://gitlab.archlinux.org/archlinux/packaging/packages/systemd/-/blob/6a2bc5773a560688e6c12ab4bcfec87df6092ec1/PKGBUILD#L124-133) DNS for *systemd-resolved* when no DNS servers are configured (manually or via DHCP/RA).

You can use [dnsperftest](https://github.com/cleanbrowsing/dnsperftest) to test the performance of the most popular DNS resolvers from your location. [dnsperf.com](https://www.dnsperf.com/#!dns-resolvers) provides global benchmarks between providers.

### Third-party DNS client software

Some DNS services also provide dedicated software:

- **alfis** — Alternative Free Identity System.
  <https://github.com/Revertron/Alfis> || [alfis](https://aur.archlinux.org/packages/alfis/) (AUR)

- **nextdns** — A DNS-over-HTTPS CLI client for NextDNS
  <https://github.com/nextdns/nextdns> || [nextdns](https://aur.archlinux.org/packages/nextdns/) (AUR)

- **opennic-up** — Automates the renewal of the DNS servers with the most responsive OpenNIC servers
  <https://github.com/kewlfft/opennic-up> || [opennic-up](https://aur.archlinux.org/packages/opennic-up/) (AUR)

## DNS servers

DNS servers can be [authoritative](https://en.wikipedia.org/wiki/Authoritative_name_server) and [recursive](https://en.wikipedia.org/wiki/Name_server#Recursive_query). If they are neither, they are called **stub resolvers** and simply forward all queries to another recursive name server. Stub resolvers are typically used to introduce DNS caching on the local host or network. Note that the same can also be achieved with a fully-fledged name server. This section compares the available DNS servers, for a more detailed comparison, refer to [Wikipedia:Comparison of DNS server software](https://en.wikipedia.org/wiki/Comparison_of_DNS_server_software).

| Name | Package | Capabilities | Capabilities | Capabilities | Capabilities | [resolvconf](Openresolv.md) | Supported protocols | Supported protocols | Supported protocols | Supported protocols | Supported protocols |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Name** | **Package** | **[Authoritative](https://en.wikipedia.org/wiki/Authoritative_name_server)** | **[Recursive](https://en.wikipedia.org/wiki/Name_server#Recursive_query)** | **[Cache](https://en.wikipedia.org/wiki/Name_server#Caching_name_server)** | [Validates](https://en.wikipedia.org/wiki/Domain_Name_System_Security_Extensions#The_lookup_procedure)<br>[DNSSEC](DNSSEC.md) | **[resolvconf](Openresolv.md)** | **[DNS](https://en.wikipedia.org/wiki/Domain_Name_System#Conventional:_DNS_over_UDP_and_TCP_ports_53_.28Do53.29)** | **[DNSCrypt](https://en.wikipedia.org/wiki/DNSCrypt)** | **[DNS over TLS](https://en.wikipedia.org/wiki/DNS_over_TLS)** | **[DNS over HTTPS](https://en.wikipedia.org/wiki/DNS_over_HTTPS)** | **[DNS over QUIC](https://en.wikipedia.org/wiki/DNS_over_QUIC)** |
| **[BIND](BIND.md)** | [bind](https://archlinux.org/packages/?name=bind) | Yes | Yes | Yes | Yes | [Yes](Openresolv.md#subscribers) | Yes | No | Yes | [Server](https://gitlab.isc.org/isc-projects/bind9/-/issues/3231) | [No](https://gitlab.isc.org/isc-projects/bind9/-/issues/4582) |
| **[CoreDNS](CoreDNS.md)** | [coredns](https://aur.archlinux.org/packages/coredns/) (AUR) | Yes | No | Yes | No | No | Yes | No | Yes | Server | [No](https://github.com/coredns/coredns/issues/5583) |
| **[DNS-over-HTTPS](DNS-over-HTTPS.md)** | [dns-over-https](https://archlinux.org/packages/?name=dns-over-https) | No | No | [No](https://github.com/m13253/dns-over-https/issues/2) | No | No | Yes | No | [No](https://github.com/m13253/dns-over-https/issues/104) | Yes | [No](https://github.com/m13253/dns-over-https/issues/129) |
| **[Deadwood](https://maradns.samiam.org/deadwood/doc/Deadwood.html) ([MaraDNS](https://en.wikipedia.org/wiki/MaraDNS) recursor)** | [maradns](https://aur.archlinux.org/packages/maradns/) (AUR) | No | Yes | Yes | No | No | Yes | No | No | No | No |
| **[dnscrypt-proxy](Dnscrypt-proxy.md)** | [dnscrypt-proxy](https://archlinux.org/packages/?name=dnscrypt-proxy) | No | No | Yes | No | No | Server | Resolver | [No](https://github.com/DNSCrypt/dnscrypt-proxy/issues/1124) | Yes | [No](https://github.com/DNSCrypt/dnscrypt-proxy/issues/1459#issuecomment-682135107) |
| **[dnsmasq](Dnsmasq.md)** | [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) | Partial¹ | No | Yes | [Yes](Dnsmasq.md#dns-server)² | [Yes](Openresolv.md#subscribers) | Yes | No | [No](https://lists.thekelleys.org.uk/pipermail/dnsmasq-discuss/2018q2/012131.html) | No | No |
| **[dnsproxy](https://github.com/AdguardTeam/dnsproxy)** | [dnsproxy](https://archlinux.org/packages/?name=dnsproxy) | No | No | Yes | [No](https://github.com/AdguardTeam/dnsproxy/issues/10) | No | Yes | Yes | Yes | Yes | Yes |
| **[Knot Resolver](Knot_Resolver.md)** | [knot-resolver](https://archlinux.org/packages/?name=knot-resolver) | No | Yes | Yes | Yes | No | Yes | No | Yes | [Server](https://knot-resolver.readthedocs.io/en/stable/daemon-bindings-net_tlssrv.html#dns-over-https-doh) | [No](https://gitlab.nic.cz/knot/knot-resolver/-/issues/548) |
| **[pdnsd](Pdnsd.md)** | [pdnsd](https://archlinux.org/packages/?name=pdnsd) | Partial¹ | Yes | Permanent | No | [Yes](Openresolv.md#subscribers) | Yes | No | No | No | No |
| **[PowerDNS Recursor](https://en.wikipedia.org/wiki/PowerDNS#Recursor)** | [powerdns-recursor](https://archlinux.org/packages/?name=powerdns-recursor) | No | Yes | Yes | [Yes](https://doc.powerdns.com/recursor/yamlsettings.html#setting-yaml-dnssec-validation)² | [Yes](Openresolv.md#subscribers) | Yes | No | [Partial](https://github.com/PowerDNS/pdns/pull/10338) | No | No |
| **[Rescached](Rescached.md)** | [rescached](https://aur.archlinux.org/packages/rescached/) (AUR) | No | No | Yes | No | [Yes](https://github.com/shuLhan/rescached-go#integration-with-openresolv) | Yes | No | Yes | Yes | No |
| **[RouteDNS](https://github.com/folbricht/routedns)** | [routedns-git](https://aur.archlinux.org/packages/routedns-git/) (AUR) | No | No | Yes³ | [No](https://github.com/folbricht/routedns/issues/123) | No | Yes | [No](https://github.com/folbricht/routedns/issues/72) | Yes | Yes | Yes |
| **[SmartDNS](https://github.com/pymumu/smartdns)** | [smartdns](https://archlinux.org/packages/?name=smartdns) | No | No | Yes | [No](https://github.com/pymumu/smartdns/issues/19) | No | Yes | No | Yes | Yes | Resolver |
| **[Stubby](Stubby.md)** | [stubby](https://archlinux.org/packages/?name=stubby) | No | No | [No](https://github.com/getdnsapi/stubby/issues/139) | [Yes](Stubby.md#enable-dnssec-validation)² | No | Server | No | Resolver | [No](https://github.com/getdnsapi/stubby/issues/278) | [No](https://github.com/getdnsapi/stubby/issues/288) |
| **[systemd-resolved](Systemd-resolved.md)** | [systemd](https://archlinux.org/packages/?name=systemd) | No | No | Yes | [Experimental](Systemd-resolved.md#dnssec)² | [Yes](Systemd-resolved.md#automatically) | Resolver and [limited server](https://github.com/systemd/systemd/issues/4621#issuecomment-260050033) | No | Resolver | [No](https://github.com/systemd/systemd/issues/8639) | [No](https://github.com/systemd/systemd/issues/23770) |
| **[Unbound](Unbound.md)** | [unbound](https://archlinux.org/packages/?name=unbound) | Partial | Yes | Yes³ | Yes | [Yes](Openresolv.md#subscribers) | Yes | Server | Yes | [Server](https://github.com/NLnetLabs/unbound/issues/308) | [Server](https://github.com/NLnetLabs/unbound/issues/743) |

1. From [Wikipedia](https://en.wikipedia.org/wiki/Comparison_of_DNS_server_software#cite_note-masqauth-32): limited authoritative support, intended for internal network use rather than public Internet use.
2. DNSSEC validation is disabled by default and must be enabled in the configuration file.
3. Supports persistent cache using the [Redis](Valkey.md) backend.

> **Tip:** DNS servers that do not support DNS over TLS can use [stunnel](Stunnel.md) to add TLS encryption. For resolver functionality this requires the ability to force using TCP when forwarding.

### Authoritative-only servers

| Name | Package | DNSSEC<br>signing | Geographic<br>balancing |
|---|---|---|---|
| **[gdnsd](https://en.wikipedia.org/wiki/Comparison_of_DNS_server_software#gdnsd)** | [gdnsd](https://archlinux.org/packages/?name=gdnsd) | [No](https://github.com/gdnsd/gdnsd/issues/65) | Yes |
| **[Knot DNS](https://en.wikipedia.org/wiki/Knot_DNS)** | [knot](https://archlinux.org/packages/?name=knot) | Yes | [Yes](https://www.knot-dns.cz/docs/latest/singlehtml/#geoip-geography-based-responses) |
| **[MaraDNS](https://en.wikipedia.org/wiki/MaraDNS)** | [maradns](https://aur.archlinux.org/packages/maradns/) (AUR) | No | No |
| **[NSD](NSD.md)** | [nsd](https://archlinux.org/packages/?name=nsd) | Yes | No |
| **[PowerDNS](PowerDNS.md)** | [powerdns](https://archlinux.org/packages/?name=powerdns) | Yes | Yes |

### Conditional forwarding

It is possible to use specific DNS resolvers when querying specific domain names. This is particularly useful when connecting to a VPN, so that queries to the VPN network are resolved by the VPN's DNS, while queries to the internet will still be resolved by your standard DNS resolver. It can also be used on local networks.

To implement it, you need to use a [local resolver](Domain_name_resolution.md#dns-servers) because glibc does not support it.

In a dynamic environment (laptops and to some extents desktops), you need to configure your resolver based on the network(s) you are connected to. The best way to do that is to use [openresolv](Openresolv.md) because it supports [multiple subscribers](Openresolv.md#subscribers). Some [network managers](Network_configuration.md#network-managers) support it, either through openresolv, or by configuring the resolver directly. NetworkManager [supports conditional forwarding without openresolv](NetworkManager/configuration.md#dns-caching-and-conditional-forwarding).

> **Note:** Although you could use other conditions for forwarding (for example, source IP address), "conditional forwarding" appears to be the name used for the "domain queried" condition.

## See also

- [Linux Network Administrators Guide](https://www.tldp.org/LDP/nag2/x-087-2-resolv.html)
- [Debian Handbook](https://www.debian.org/doc/manuals/debian-handbook/sect.hostname-name-service.en.html#sect.name-resolution)
- [RFC:7706](https://tools.ietf.org/html/rfc7706) - Decreasing Access Time to Root Servers by Running One on Loopback
- [Domain name system overview](http://linux-ip.net/pages/diagrams.html#domain-name-system-overview) - Diagram about DNS
- [What does DNS stand for](https://www.copahost.com/blog/what-does-dns-stand-for/)

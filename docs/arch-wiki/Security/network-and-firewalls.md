---
title: "Security: Network and firewalls"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Network_and_firewalls"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Network and firewalls

## Firewalls

While the stock Arch kernel is capable of using [Netfilter](https://en.wikipedia.org/wiki/Netfilter)'s [nftables](../Nftables.md) (and its predecessor [iptables](../Iptables.md)), the services are not [enabled](../Help/Reading.md#control-of-systemd-units) by default. It is highly recommended to set up some form of firewall to protect the services running on the system. Many resources (including ArchWiki) do not state explicitly which services are worth protecting, so enabling a firewall is a good precaution.

- See [nftables](../Nftables.md) for general information.
- See [Uncomplicated Firewall](../Uncomplicated_Firewall.md) for a guide on setting up a basic firewall.
- See [Category:Firewalls](../Category/Firewalls.md) for other ways of setting up netfilter.
- See [Ipset](../Ipset.md) for blocking lists of ip addresses, such as those from Bluetack.

### Open ports

Some services listen for inbound traffic on open network ports. It is important to only bind these services to the addresses and interfaces that are strictly necessary. It may be possible for a remote attacker to [exploit flawed network protocols to access exposed services](https://samy.pl/slipstream/). This can even happen with [processes bound to localhost](https://nvd.nist.gov/vuln/detail/CVE-2019-13450).

In general, if a service only needs to be accessible to the local system, bind to a Unix domain socket ([unix(7)](https://man.archlinux.org/man/unix.7)) or a loopback address such as `localhost` instead of a non-loopback address like `0.0.0.0/0`.

If a service needs to be accessible to other systems via the network, control the access with strict [firewall](../Category/Firewalls.md) rules and configure authentication, authorization and encryption whenever possible.

You can list all current open ports with `ss -l`. To show all **l**istening **p**rocesses and their **n**umeric **t**cp and **u**dp port numbers:

```
# ss -lpntu
```

See [ss(8)](https://man.archlinux.org/man/ss.8) for more options.

## Kernel parameters

Kernel parameters which affect networking can be set using [Sysctl](../Sysctl.md). For how to do this, see [Sysctl#TCP/IP stack hardening](../Sysctl.md#tcpip-stack-hardening).

## SSH

To mitigate [brute-force attacks](https://en.wikipedia.org/wiki/Brute-force_attack) it is recommended to enforce key-based authentication. For OpenSSH see [OpenSSH#Protection](../OpenSSH/server-usage.md#protection) for more recommendations. Alternatively [Fail2ban](../Fail2ban.md) or [Sshguard](../Sshguard.md) offer lesser forms of protection by monitoring logs and writing [firewall](../Category/Firewalls.md) rules but open up the potential for a denial of service, since an attacker can [spoof](https://en.wikipedia.org/wiki/Spoofing_attack#Spoofing_and_TCP.2FIP) packets as if they came from the administrator after identifying their address. Spoofing IP has lines of defense, such as by [reverse path filtering](../Sysctl.md#reverse-path-filtering) and [disabling ICMP redirects](../Sysctl.md#disable-icmp-redirects).

You may want to harden authentication even more by using two-factor authentication. [Google Authenticator](../Google_Authenticator.md) provides a two-step authentication procedure using one-time passcodes (OTP).

Denying root login is also a good practice, both for tracing intrusions and adding an additional layer of security before root access. For OpenSSH, see [OpenSSH#Deny](../OpenSSH/server-usage.md#deny).

Mozilla publishes an [OpenSSH configuration guide](https://infosec.mozilla.org/guidelines/openssh.html) which configures more verbose audit logging and restricts ciphers.

## DNS

The default domain name resolution (DNS) configuration is highly compatible but has security weaknesses. See [DNS privacy and security](../Domain_name_resolution.md#privacy-and-security) for more information.

## Proxies

Proxies are commonly used as an extra layer between applications and the network, sanitizing data from untrusted sources. The attack surface of a small proxy running with lower privileges is significantly smaller than a complex application running with the end user privileges.

For example the DNS resolver is implemented in [glibc](https://archlinux.org/packages/?name=glibc), that is linked with the application (that may be running as root), so a bug in the DNS resolver might lead to a remote code execution. This can be prevented by installing a DNS caching server, such as [dnsmasq](../Dnsmasq.md), which acts as a proxy. [\[20\]](https://googleonlinesecurity.blogspot.it/2016/02/cve-2015-7547-glibc-getaddrinfo-stack.html)

## Managing TLS certificates

See [TLS#Trust management](../Transport_Layer_Security.md#trust-management).

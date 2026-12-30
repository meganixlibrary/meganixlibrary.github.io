---
title: "systemd-resolved"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Systemd/resolved"
license: "MIT"
updated: "2026-07-05"
revision: 32819
categories: ["Systemd", "Networking", "DNS"]
aliases: ["Systemd-resolved"]
---

# systemd-resolved

[systemd-resolved](https://www.freedesktop.org/software/systemd/man/systemd-resolved.html) is a [systemd](../Systemd.md) service that provides network name resolution to local applications via a D-Bus interface, the resolve NSS service (nss-resolve(8)), and a local DNS stub listener on 127.0.0.53. See systemd-resolved(8) for the usage.

## Secure DNS and Captive Portal

Secure DNS will break most captive portals like those of public or hotel wifi access points, resulting in inability to gain internet access through such access points.

In that case, use `networkctl status ${wlan interface}` to show the default DNS provided by the network, and temporarily change nameserver inside `/etc/resolv.conf` from `127.0.0.53` to the provided one.

Alternatively, if you have Chromium installed, you can use the `programs.captive-browser.enable` Chromium wrapper, which is "Dedicated Chrome instance to log into captive portals without messing with DNS settings".

## Configuration Example: Enforce secure DNS

See also [Encrypted DNS](../Encrypted_DNS.md).

The following configuration configures resolved daemon to use the public DNS resolver provided by [Cloudflare](https://www.cloudflare.com/learning/dns/what-is-1.1.1.1/). DNSSEC and DNS-over-TLS is enabled for authenticity and encryption.

```nix
networking.nameservers = [
  "1.1.1.1"
  "1.0.0.1"
];

services.resolved = {
  enable = true;
  settings.Resolve = {
    DNSSEC = "true";
    Domains = [ "~." ];
    DNSOverTLS = "true";
    FallbackDNS = [
      "1.1.1.1"
      "1.0.0.1"
    ];
  };
};
```

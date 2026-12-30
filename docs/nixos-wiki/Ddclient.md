---
title: "Ddclient"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Ddclient"
license: "MIT"
updated: "2026-02-11"
revision: 29952
categories: ["Server", "Networking"]
---

# Ddclient

[Ddclient](https://github.com/ddclient/ddclient) is a program that can dynamically update your [DNS](https://en.wikipedia.org/wiki/Domain_Name_System) records for a variety of providers. This is helpful if you're hosting a server without a static IP address.

## Installation & Configuration

Below is an example configuration to dynamically update your records in [Cloudflare DNS](https://www.cloudflare.com/application-services/products/dns/)

`configuration.nix`
```nix
{
  ...
  services.ddclient = {
    enable = true;
    interval = "5min";
    protocol = "cloudflare";
    username = "token";
    passwordFile = "/path/to/api.key";
    domains = [ "example.com" ];
    zone = "example.com";
    ssl = true;
  };
  ...
}
```

[`Interval`](https://search.nixos.org/options?show=services.ddclient.interval) may be set to a time of your choosing, check your DNS provider's documentation to ensure that you aren't sending requests too frequently. For formatting, run `man 7 systemd.time` or reference the [online man pages](https://man7.org/linux/man-pages/man7/systemd.time.7.html).

### Using Your DNS Provider

For more in depth info on using ddclient for a specific DNS provider visit the [ddclient documentation](https://ddclient.net/protocols.html). If your provider isn't listed there try searching for the name of your DNS provider in the [ddclient source code](https://github.com/ddclient/ddclient/blob/main/ddclient.in). Modify the above configuration with the relevant [`protocol`](https://search.nixos.org/options?show=services.ddclient.protocol), [`username`](https://search.nixos.org/options?show=services.ddclient.username), [`passwordFile`](https://search.nixos.org/options?show=services.ddclient.passwordFile), [`domain`](https://search.nixos.org/options?show=services.ddclient.domain), and [`zone`](https://search.nixos.org/options?show=services.ddclient.zone) from the documentation or source code.

#### Cloudflare

`ddclient.in`
```
Configuration variables applicable to the 'cloudflare' protocol are:
   protocol=cloudflare          ##
   server=fqdn.of.service       ## defaults to api.cloudflare.com/client/v4
   login=service-login          ## login email when using a global API key
   password=service-password    ## An API token, it must have the permissions "Zone - DNS - Edit" and "Zone - Zone - Read". The Zone resources must be "Include - All zones".
   fully.qualified.host         ## the host registered with the service.
```

This excerpt of [ddclient.in](https://github.com/ddclient/ddclient/blob/main/ddclient.in) describes the specific options needed for Cloudflare. Reference the above nix configuration to understand the mapping between the ddclient config and the Nix config.

## Troubleshooting

Adding [`verbose = true`](https://search.nixos.org/options?show=services.ddclient.verbose) to your ddclient config will enable debug logs on the [systemd](Systemd.md) unit. The debug logs can help verify that the client is able to reach your DNS provider even if it doesn't need to change the DNS records.

## References

1. [ddclient source code](https://github.com/ddclient/ddclient)
2. [ddclient documentation](https://ddclient.net/)

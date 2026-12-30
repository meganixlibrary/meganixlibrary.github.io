---
title: "IPv6 Configuration"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-ipv6"
license: "MIT"
---

# IPv6 Configuration

IPv6 is enabled by default. Stateless address autoconfiguration is used to automatically assign IPv6 addresses to all interfaces, and Privacy Extensions (RFC 4941) are enabled by default. You can adjust the default for this by setting [`networking.tempAddresses`](../../nixos-options/networking.md#networkingtempaddresses). This option may be overridden on a per-interface basis by [`networking.interfaces.<name>.tempAddress`](../../nixos-options/networking/interfaces.md#networkinginterfacesnametempaddress). You can disable IPv6 support globally by setting:

```nix
{ networking.enableIPv6 = false; }
```

You can disable IPv6 on a single interface using a normal sysctl (in this example, we use interface `eth0`):

```nix
{ boot.kernel.sysctl."net.ipv6.conf.eth0.disable_ipv6" = true; }
```

As with IPv4 networking interfaces are automatically configured via DHCPv6. You can configure an interface manually:

```nix
{
  networking.interfaces.eth0.ipv6.addresses = [
    {
      address = "fe00:aa:bb:cc::2";
      prefixLength = 64;
    }
  ];
}
```

For configuring a gateway, optionally with explicitly specified interface:

```nix
{
  networking.defaultGateway6 = {
    address = "fe00::1";
    interface = "enp0s3";
  };
}
```

See [IPv4 Configuration](ipv4-config.md) for similar examples and additional information.

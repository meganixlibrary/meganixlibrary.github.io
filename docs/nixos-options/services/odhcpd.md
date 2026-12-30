---
title: "services.odhcpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.odhcpd"
license: "MIT"
options: 4
---

# services.odhcpd

## `services.odhcpd.enable`

Whether to enable odhcpd, the OpenWrt DHCP, DHCPv6 and router advertisement server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/odhcpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/odhcpd.nix)

## `services.odhcpd.package`

The odhcpd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.odhcpd
```

**Declared in:** [nixos/modules/services/networking/odhcpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/odhcpd.nix)

## `services.odhcpd.openFirewall`

Whether to open UDP ports 67 (DHCPv4) and 547 (DHCPv6) in the firewall, on the interfaces named by the `ifname` (or `networkid`) of each `dhcp` section.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/odhcpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/odhcpd.nix)

## `services.odhcpd.settings`

odhcpd configuration, written to the `dhcp` file in UCI format. See <https://github.com/openwrt/odhcpd#configuration> for the available options.

**Type:** `open submodule of UCI configuration (section type, then section name, then options)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  dhcp = {
    lan = {
      dhcpv4 = "disabled";
      dhcpv6 = "disabled";
      dns = [
        "fd00::53"
      ];
      ifname = "br0";
      ra = "server";
      ra_flags = [
        "none"
      ];
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/odhcpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/odhcpd.nix)

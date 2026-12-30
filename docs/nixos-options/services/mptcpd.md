---
title: "services.mptcpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mptcpd"
license: "MIT"
options: 3
---

# services.mptcpd

## `services.mptcpd.enable`

Whether to enable the Multipath TCP path management daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mptcpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mptcpd.nix)

## `services.mptcpd.package`

The mptcpd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mptcpd
```

**Declared in:** [nixos/modules/services/networking/mptcpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mptcpd.nix)

## `services.mptcpd.settings`

mptcpd configuration written to `/etc/mptcpd/mptcpd.conf`.

See `mptcpd(8)` for details about available options and syntax.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  core = {
    "addr-flags" = "subflow";
    "notify-flags" = "existing,skip_link_local,skip_loopback,check_route";
    "load-plugins" = "addr_adv,sspi";
  };
}
```

**Declared in:** [nixos/modules/services/networking/mptcpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mptcpd.nix)

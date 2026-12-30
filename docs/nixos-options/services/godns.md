---
title: "services.godns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.godns"
license: "MIT"
options: 4
---

# services.godns

## `services.godns.enable`

Whether to enable GoDNS service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/godns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/godns.nix)

## `services.godns.package`

The godns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.godns
```

**Declared in:** [nixos/modules/services/networking/godns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/godns.nix)

## `services.godns.loadCredential`

This can be used to pass secrets to the systemd service without adding them to the nix store.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "login_token:/path/to/login_token"
]
```

**Declared in:** [nixos/modules/services/networking/godns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/godns.nix)

## `services.godns.settings`

Configuration for GoDNS. Refer to the [configuration section](https://github.com/TimothyYe/godns?tab=readme-ov-file#configuration) in the GoDNS GitHub repository for details.

**Type:** `open submodule of (YAML 1.1 value)`

**Example:**

```nix
{
  domains = [
    {
      domain_name = "example.com";
      sub_domains = [
        "foo"
      ];
    }
  ];
  interval = 300;
  ip_type = "IPv6";
  ipv6_urls = [
    "https://api6.ipify.org"
    "https://ip2location.io/ip"
    "https://v6.ipinfo.io/ip"
  ];
  login_token_file = "$CREDENTIALS_DIRECTORY/login_token";
  provider = "Cloudflare";
}
```

**Declared in:** [nixos/modules/services/networking/godns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/godns.nix)

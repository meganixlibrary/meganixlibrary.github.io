---
title: "services.go-autoconfig"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.go-autoconfig"
license: "MIT"
options: 2
---

# services.go-autoconfig

## `services.go-autoconfig.enable`

Whether to enable IMAP/SMTP autodiscover feature for mail clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/go-autoconfig.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-autoconfig.nix)

## `services.go-autoconfig.settings`

Configuration for go-autoconfig. See <https://github.com/L11R/go-autoconfig/blob/master/config.yml> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  service_addr = ":1323";
  domain = "autoconfig.example.org";
  imap = {
    server = "example.org";
    port = 993;
  };
  smtp = {
    server = "example.org";
    port = 465;
  };
}
```

**Declared in:** [nixos/modules/services/networking/go-autoconfig.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/go-autoconfig.nix)

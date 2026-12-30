---
title: "services.sniproxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.sniproxy"
license: "MIT"
options: 4
---

# services.sniproxy

## `services.sniproxy.enable`

Whether to enable sniproxy server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/sniproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sniproxy.nix)

## `services.sniproxy.config`

sniproxy.conf configuration excluding the daemon username and pid file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  error_log {
    filename /var/log/sniproxy/error.log
  }
  access_log {
    filename /var/log/sniproxy/access.log
  }
  listen 443 {
    proto tls
  }
  table {
    example.com 192.0.2.10
    example.net 192.0.2.20
  }
''
```

**Declared in:** [nixos/modules/services/networking/sniproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sniproxy.nix)

## `services.sniproxy.group`

Group under which sniproxy runs.

**Type:** `string`

**Default:**

```nix
"sniproxy"
```

**Declared in:** [nixos/modules/services/networking/sniproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sniproxy.nix)

## `services.sniproxy.user`

User account under which sniproxy runs.

**Type:** `string`

**Default:**

```nix
"sniproxy"
```

**Declared in:** [nixos/modules/services/networking/sniproxy.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/sniproxy.nix)

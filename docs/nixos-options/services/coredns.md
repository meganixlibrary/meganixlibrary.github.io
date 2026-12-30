---
title: "services.coredns"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.coredns"
license: "MIT"
options: 4
---

# services.coredns

## `services.coredns.enable`

Whether to enable Coredns dns server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/coredns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/coredns.nix)

## `services.coredns.package`

The coredns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.coredns
```

**Declared in:** [nixos/modules/services/networking/coredns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/coredns.nix)

## `services.coredns.config`

Verbatim Corefile to use. See <https://coredns.io/manual/toc/#configuration> for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  . {
    whoami
  }
''
```

**Declared in:** [nixos/modules/services/networking/coredns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/coredns.nix)

## `services.coredns.extraArgs`

Extra arguments to pass to coredns.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-dns.port=53"
]
```

**Declared in:** [nixos/modules/services/networking/coredns.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/coredns.nix)

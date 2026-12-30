---
title: "services.kiwix-serve"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kiwix-serve"
license: "MIT"
options: 8
---

# services.kiwix-serve

## `services.kiwix-serve.enable`

Whether to enable the kiwix-serve server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

## `services.kiwix-serve.package`

The kiwix-tools package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kiwix-tools
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

## `services.kiwix-serve.address`

Listen only on the specified IP address. Specify "ipv4", "ipv6" or "all" to listen on all IPv4, IPv6, or both types of addresses, respectively.

**Type:** `string`

**Default:**

```nix
"all"
```

**Example:**

```nix
"ipv4"
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

## `services.kiwix-serve.extraArgs`

Extra arguments to pass to kiwix-serve.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
  "--skipInvalid"
]
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

## `services.kiwix-serve.library`

A set of ZIM files to serve. The key is used as the name for the ZIM files (e.g. in the example, the files will be served as `wikipedia.zim` and `nix.zim`).

Exclusive with [services.kiwix-serve.libraryPath](#serviceskiwix-servelibrarypath).

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  wikipedia = "/data/wikipedia_en_all_maxi_2026-02.zim";
  nix = pkgs.fetchurl {
    url = "https://download.kiwix.org/zim/devdocs/devdocs_en_nix_2026-01.zim";
    hash = "sha256-QxB9qDKSzzEU8t4droI08BXdYn+HMVkgiJMO3SoGTqM=";
  };
}
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

## `services.kiwix-serve.libraryPath`

An XML library file listing ZIM files to serve. For more information, see <https://wiki.kiwix.org/wiki/Kiwix-manage>.

Exclusive with [services.kiwix-serve.library](#serviceskiwix-servelibrary).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/library.xml"
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

## `services.kiwix-serve.openFirewall`

Whether to open the firewall for the configured port.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

## `services.kiwix-serve.port`

The port on which to run kiwix-serve.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/misc/kiwix-serve.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/kiwix-serve.nix)

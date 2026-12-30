---
title: "services.chromadb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.chromadb"
license: "MIT"
options: 6
---

# services.chromadb

## `services.chromadb.enable`

Whether to enable ChromaDB, an open-source AI application database.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/chromadb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/chromadb.nix)

## `services.chromadb.package`

The chromadb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.python3Packages.chromadb
```

**Declared in:** [nixos/modules/services/databases/chromadb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/chromadb.nix)

## `services.chromadb.dbpath`

Location where ChromaDB stores its files

**Type:** `string`

**Default:**

```nix
"/var/lib/chromadb"
```

**Declared in:** [nixos/modules/services/databases/chromadb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/chromadb.nix)

## `services.chromadb.host`

Defines the IP address by which ChromaDB will be accessible.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/databases/chromadb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/chromadb.nix)

## `services.chromadb.openFirewall`

Whether to automatically open the specified TCP port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/databases/chromadb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/chromadb.nix)

## `services.chromadb.port`

Defined the port number to listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8000
```

**Declared in:** [nixos/modules/services/databases/chromadb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/chromadb.nix)

---
title: "services.tika"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tika"
license: "MIT"
options: 7
---

# services.tika

## `services.tika.enable`

Whether to enable Apache Tika server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/tika.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/tika.nix)

## `services.tika.enableOcr`

Whether to enable OCR support by adding the `tesseract` package as a dependency.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/tika.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/tika.nix)

## `services.tika.package`

The tika package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tika
```

**Declared in:** [nixos/modules/services/search/tika.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/tika.nix)

## `services.tika.configFile`

The Apache Tika configuration (XML) file to use.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
./tika/tika-config.xml
```

**Declared in:** [nixos/modules/services/search/tika.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/tika.nix)

## `services.tika.listenAddress`

The Apache Tika bind address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/search/tika.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/tika.nix)

## `services.tika.openFirewall`

Whether to open the firewall for Apache Tika. This adds `services.tika.port` to `networking.firewall.allowedTCPPorts`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/search/tika.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/tika.nix)

## `services.tika.port`

The Apache Tike port to listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9998
```

**Declared in:** [nixos/modules/services/search/tika.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/tika.nix)

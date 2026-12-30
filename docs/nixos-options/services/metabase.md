---
title: "services.metabase"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.metabase"
license: "MIT"
options: 8
---

# services.metabase

## `services.metabase.enable`

Whether to enable Metabase service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

## `services.metabase.package`

The metabase package to use.

**Type:** `package`

**Default:**

```nix
pkgs.metabase
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

## `services.metabase.listen.ip`

IP address that Metabase should listen on.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

## `services.metabase.listen.port`

Listen port for Metabase.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

## `services.metabase.openFirewall`

Open ports in the firewall for Metabase.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

## `services.metabase.ssl.enable`

Whether to enable SSL (https) support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

## `services.metabase.ssl.keystore`

[Java KeyStore](https://www.digitalocean.com/community/tutorials/java-keytool-essentials-working-with-java-keystores) file containing the certificates.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/metabase/metabase.jks"
```

**Example:**

```nix
"/etc/secrets/keystore.jks"
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

## `services.metabase.ssl.port`

Listen port over SSL (https) for Metabase.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8443
```

**Declared in:** [nixos/modules/services/misc/metabase.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/metabase.nix)

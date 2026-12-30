---
title: "services.kasmweb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kasmweb"
license: "MIT"
options: 15
---

# services.kasmweb

## `services.kasmweb.enable`

Whether to enable kasmweb.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.datastorePath`

The directory used to store all data for kasmweb.

**Type:** `string`

**Default:**

```nix
"/var/lib/kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.defaultAdminPassword`

default admin password to use.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.defaultGuacToken`

default guac token to use.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.defaultManagerToken`

default manager token to use.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.defaultRegistrationToken`

default registration token to use.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.defaultUserPassword`

default user password to use.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.listenAddress`

The address on which kasmweb should listen.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.listenPort`

The port on which kasmweb should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
443
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.networkSubnet`

The network subnet to use for the containers.

**Type:** `string`

**Default:**

```nix
"172.20.0.0/16"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.postgres.password`

password to use for the postgres database.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.postgres.user`

Username to use for the postgres database.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.redisPassword`

password to use for the redis cache.

**Type:** `string`

**Default:**

```nix
"kasmweb"
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.sslCertificate`

The SSL certificate to be used for kasmweb.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

## `services.kasmweb.sslCertificateKey`

The SSL certificate's key to be used for kasmweb. Make sure to specify this as a string and not a literal path, so that it is not accidentally included in your nixstore.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/kasmweb/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/kasmweb/default.nix)

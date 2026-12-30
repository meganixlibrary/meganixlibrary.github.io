---
title: "services.tusd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.tusd"
license: "MIT"
options: 12
---

# services.tusd

## `services.tusd.enable`

Whether to enable tus resumable upload protocol server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.basePath`

The basepath of the HTTP server.

**Type:** `string`

**Default:**

```nix
"/files/"
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.behindProxy`

Whether to respect X-Forwarded-\* and similar headers which may be set by proxies.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.extraArgs`

Additional arguments given to tusd.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-verbose"
  "-log-format=json"
]
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.hooksEnabledEvents`

The list of enabled hook events.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "pre-create"
  "post-finish"
]
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.hooksHttp`

The HTTP endpoint to which hook events will be sent to.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://localhost:8081/hooks"
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.host`

The host to bind the HTTP server to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.maxSize`

The maximum size of a single upload in bytes.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.networkTimeout`

The timeout for reading the request and writing the response. If tusd does not receive data for this duration, it will consider the connection dead.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.openFirewall`

Whether to open the firewall port for tusd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.port`

The port to bind the HTTP server to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

## `services.tusd.uploadDir`

The directory to store uploads in.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/tusd/data"
```

**Declared in:** [nixos/modules/services/web-servers/tusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/tusd.nix)

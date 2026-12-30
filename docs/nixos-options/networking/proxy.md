---
title: "networking.proxy"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.proxy"
license: "MIT"
options: 7
---

# networking.proxy

## `networking.proxy.allProxy`

This option specifies the all_proxy environment variable.

**Type:** `null or string`

**Default:**

```nix
config.networking.proxy.default
```

**Example:**

```nix
"http://127.0.0.1:3128"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.proxy.default`

This option specifies the default value for httpProxy, httpsProxy, ftpProxy and rsyncProxy.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"http://127.0.0.1:3128"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.proxy.ftpProxy`

This option specifies the ftp_proxy environment variable.

**Type:** `null or string`

**Default:**

```nix
config.networking.proxy.default
```

**Example:**

```nix
"http://127.0.0.1:3128"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.proxy.httpProxy`

This option specifies the http_proxy environment variable.

**Type:** `null or string`

**Default:**

```nix
config.networking.proxy.default
```

**Example:**

```nix
"http://127.0.0.1:3128"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.proxy.httpsProxy`

This option specifies the https_proxy environment variable.

**Type:** `null or string`

**Default:**

```nix
config.networking.proxy.default
```

**Example:**

```nix
"http://127.0.0.1:3128"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.proxy.noProxy`

This option specifies the no_proxy environment variable. If a default proxy is used and noProxy is null, then noProxy will be set to 127.0.0.1,localhost.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"127.0.0.1,localhost,.localdomain"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

## `networking.proxy.rsyncProxy`

This option specifies the rsync_proxy environment variable.

**Type:** `null or string`

**Default:**

```nix
config.networking.proxy.default
```

**Example:**

```nix
"http://127.0.0.1:3128"
```

**Declared in:** [nixos/modules/config/networking.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/networking.nix)

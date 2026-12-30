---
title: "services.pbgopy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/pbgopy.html"
license: "MIT"
options: 4
---

# services.pbgopy

## `services.pbgopy.enable`

Whether to enable pbgopy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/pbgopy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pbgopy.nix)

## `services.pbgopy.cache.ttl`

The TTL for the cache. Use `"0s"` to disable it.

**Type:** `string`

**Default:**

```nix
"24h"
```

**Example:**

```nix
"10m"
```

**Declared in:** [home-manager/modules/services/pbgopy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pbgopy.nix)

## `services.pbgopy.httpAuth`

Basic HTTP authentication's username and password. Both the username and password are escaped.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"user:pass"
```

**Declared in:** [home-manager/modules/services/pbgopy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pbgopy.nix)

## `services.pbgopy.port`

The port to host the pbgopy server on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9090
```

**Example:**

```nix
8080
```

**Declared in:** [home-manager/modules/services/pbgopy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/pbgopy.nix)

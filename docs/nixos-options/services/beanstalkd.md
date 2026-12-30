---
title: "services.beanstalkd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.beanstalkd"
license: "MIT"
options: 4
---

# services.beanstalkd

## `services.beanstalkd.enable`

Whether to enable the Beanstalk work queue.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/beanstalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/beanstalkd.nix)

## `services.beanstalkd.listen.address`

IP address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/beanstalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/beanstalkd.nix)

## `services.beanstalkd.listen.port`

TCP port that will be used to accept client connections.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
11300
```

**Declared in:** [nixos/modules/services/misc/beanstalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/beanstalkd.nix)

## `services.beanstalkd.openFirewall`

Whether to open ports in the firewall for the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/beanstalkd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/beanstalkd.nix)

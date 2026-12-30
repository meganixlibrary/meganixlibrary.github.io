---
title: "services.nats"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nats"
license: "MIT"
options: 9
---

# services.nats

## `services.nats.enable`

Whether to enable NATS messaging system.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.dataDir`

The NATS data directory. Only used if JetStream is enabled, for storing stream metadata and messages.

If left as the default value this directory will automatically be created before the NATS server starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/nats"
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.group`

Group under which NATS runs.

**Type:** `string`

**Default:**

```nix
"nats"
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.jetstream`

Whether to enable JetStream.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.port`

Port on which to listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4222
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.serverName`

Name of the NATS server, must be unique if clustered.

**Type:** `string`

**Default:**

```nix
"nats"
```

**Example:**

```nix
"n1-c3"
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.settings`

Declarative NATS configuration. See the [ NATS documentation](https://docs.nats.io/nats-server/configuration) for a list of options.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  jetstream = {
    max_mem = "1G";
    max_file = "10G";
  };
};
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.user`

User account under which NATS runs.

**Type:** `string`

**Default:**

```nix
"nats"
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

## `services.nats.validateConfig`

If true, validate nats config at build time. When the config can't be checked during build time, for example when it includes other files, disable this option.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/nats.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/nats.nix)

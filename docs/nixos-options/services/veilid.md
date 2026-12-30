---
title: "services.veilid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.veilid"
license: "MIT"
options: 22
---

# services.veilid

## `services.veilid.enable`

Whether to enable Veilid Headless Node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.openFirewall`

Whether to open firewall on ports 5150/tcp, 5150/udp

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings`

Build veilid-server.conf with nix expression. Check [Configuration Keys](https://veilid.gitlab.io/developer-book/admin/config.html#configuration-keys).

**Type:** `open submodule of (YAML 1.1 value)`

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.client_api.ipc_directory`

IPC directory where file sockets are stored.

**Type:** `string`

**Default:**

```nix
"/var/db/veilid-server/ipc"
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.client_api.ipc_enabled`

veilid-server will respond to Python and other JSON client requests.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.block_store.directory`

The filesystem directory to store blocks for the block store.

**Type:** `null or string`

**Default:**

```nix
"/var/db/veilid-server/block_store"
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.capabilities.disable`

A list of capabilities to disable (for example, DHTV to say you cannot store DHT information).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "APPM"
]
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.network.detect_address_changes`

Should veilid-core detect and notify on network address changes?

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.network.dht.min_peer_count`

Minimum number of nodes to keep in the peer table.

**Type:** `null or signed integer or floating point number`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.network.routing_table.bootstrap`

Host name of existing well-known Veilid bootstrap servers for the network to connect to.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.network.routing_table.public_keys`

Base64-encoded public key for the node, used as the node's ID.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.network.upnp`

Should the app try to improve its incoming network connectivity using UPnP?

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.protected_store.allow_insecure_fallback`

If we can't use system-provided secure storage, should we proceed anyway?

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.protected_store.always_use_insecure_storage`

Should we bypass any attempt to use system-provided secure storage?

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.protected_store.directory`

The filesystem directory to store your protected store in.

**Type:** `string`

**Default:**

```nix
"/var/db/veilid-server/protected_store"
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.core.table_store.directory`

The filesystem directory to store your table store within.

**Type:** `string`

**Default:**

```nix
"/var/db/veilid-server/table_store"
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.logging.api.enabled`

Events of type 'api' will be logged.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.logging.api.level`

The minimum priority of api events to be logged.

**Type:** `string`

**Default:**

```nix
"info"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.logging.system.enabled`

Events of type 'system' will be logged.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.logging.system.level`

The minimum priority of system events to be logged.

**Type:** `string`

**Default:**

```nix
"info"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.logging.terminal.enabled`

Events of type 'terminal' will be logged.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

## `services.veilid.settings.logging.terminal.level`

The minimum priority of terminal events to be logged.

**Type:** `string`

**Default:**

```nix
"info"
```

**Example:**

```nix
"debug"
```

**Declared in:** [nixos/modules/services/networking/veilid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/veilid.nix)

---
title: "services.kapacitor"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kapacitor"
license: "MIT"
options: 18
---

# services.kapacitor

## `services.kapacitor.enable`

Whether to enable kapacitor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.alerta.enable`

Whether to enable kapacitor alerta integration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.alerta.environment`

Default Alerta environment

**Type:** `string`

**Default:**

```nix
"Production"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.alerta.origin`

Default origin of alert

**Type:** `string`

**Default:**

```nix
"kapacitor"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.alerta.token`

Default Alerta authentication token

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.alerta.url`

The URL to the Alerta REST API

**Type:** `string`

**Default:**

```nix
"http://localhost:5000"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.bind`

Address to bind to. The default is to bind to all addresses

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.dataDir`

Location where Kapacitor stores its state

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/kapacitor"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.defaultDatabase.enable`

Whether to enable kapacitor.defaultDatabase.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.defaultDatabase.password`

The password to connect to the remote InfluxDB server

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.defaultDatabase.url`

The URL to an InfluxDB server that serves as the default database

**Type:** `string`

**Example:**

```nix
"http://localhost:8086"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.defaultDatabase.username`

The username to connect to the remote InfluxDB server

**Type:** `string`

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.extraConfig`

These lines go into kapacitord.conf verbatim.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.group`

Group under which Kapacitor runs

**Type:** `string`

**Default:**

```nix
"kapacitor"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.loadDirectory`

Directory where to load services from, such as tasks, templates and handlers (or null to disable service loading on startup)

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.port`

Port of Kapacitor

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9092
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.taskSnapshotInterval`

Specifies how often to snapshot the task state (in InfluxDB time units)

**Type:** `string`

**Default:**

```nix
"1m0s"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

## `services.kapacitor.user`

User account under which Kapacitor runs

**Type:** `string`

**Default:**

```nix
"kapacitor"
```

**Declared in:** [nixos/modules/services/monitoring/kapacitor.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kapacitor.nix)

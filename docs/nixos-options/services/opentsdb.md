---
title: "services.opentsdb"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opentsdb"
license: "MIT"
options: 6
---

# services.opentsdb

## `services.opentsdb.enable`

Whether to enable OpenTSDB.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/opentsdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/opentsdb.nix)

## `services.opentsdb.package`

The opentsdb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opentsdb
```

**Declared in:** [nixos/modules/services/databases/opentsdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/opentsdb.nix)

## `services.opentsdb.config`

The contents of OpenTSDB's configuration file

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  tsd.core.auto_create_metrics = true
  tsd.http.request.enable_chunked  = true
''
```

**Declared in:** [nixos/modules/services/databases/opentsdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/opentsdb.nix)

## `services.opentsdb.group`

Group account under which OpenTSDB runs.

**Type:** `string`

**Default:**

```nix
"opentsdb"
```

**Declared in:** [nixos/modules/services/databases/opentsdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/opentsdb.nix)

## `services.opentsdb.port`

Which port OpenTSDB listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4242
```

**Declared in:** [nixos/modules/services/databases/opentsdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/opentsdb.nix)

## `services.opentsdb.user`

User account under which OpenTSDB runs.

**Type:** `string`

**Default:**

```nix
"opentsdb"
```

**Declared in:** [nixos/modules/services/databases/opentsdb.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/opentsdb.nix)

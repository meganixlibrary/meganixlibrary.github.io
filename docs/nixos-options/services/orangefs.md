---
title: "services.orangefs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.orangefs"
license: "MIT"
options: 21
---

# services.orangefs

## `services.orangefs.client.enable`

Whether to enable OrangeFS client daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/client.nix)

## `services.orangefs.client.extraOptions`

Extra command line options for pvfs2-client.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/client.nix)

## `services.orangefs.client.fileSystems`

The orangefs file systems to be mounted. This option is preferred over using [`fileSystems`](../fileSystems.md#filesystems-1) directly since the pvfs client service needs to be running for it to be mounted.

**Type:** `list of (submodule)`

**Example:**

```nix
[
  {
    mountPoint = "/orangefs";
    target = "tcp://server:3334/orangefs";
  }
]
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/client.nix)

## `services.orangefs.client.fileSystems.*.mountPoint`

Mount point.

**Type:** `string`

**Default:**

```nix
"/orangefs"
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/client.nix)

## `services.orangefs.client.fileSystems.*.options`

Mount options

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/client.nix)

## `services.orangefs.client.fileSystems.*.target`

Target URL

**Type:** `string`

**Example:**

```nix
"tcp://server:3334/orangefs"
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/client.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/client.nix)

## `services.orangefs.server.enable`

Whether to enable OrangeFS server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.BMIModules`

List of BMI modules to load.

**Type:** `list of string`

**Default:**

```nix
[
  "bmi_tcp"
]
```

**Example:**

```nix
[
  "bmi_tcp"
  "bmi_ib"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.dataStorageSpace`

Directory for data storage.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/storage"
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.extraConfig`

Extra config for the global section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.extraDefaults`

Extra config for `<Defaults>` section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.fileSystems`

These options will create the `<FileSystem>` sections of config file.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  orangefs = { };
}
```

**Example:**

```nix
{
  fs1 = {
    id = 101;
  };

  fs2 = {
    id = 102;
  };
}
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.fileSystems.<name>.extraConfig`

Extra config for `<FileSystem>` section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.fileSystems.<name>.extraStorageHints`

Extra config for `<StorageHints>` section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.fileSystems.<name>.id`

File system ID (must be unique within configuration).

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.fileSystems.<name>.rootHandle`

File system root ID.

**Type:** `signed integer`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.fileSystems.<name>.troveSyncData`

Sync data.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.fileSystems.<name>.troveSyncMeta`

Sync meta data.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.logType`

Destination for log messages.

**Type:** `one of "file", "syslog"`

**Default:**

```nix
"syslog"
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.metadataStorageSpace`

Directory for meta data storage.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/data/meta"
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

## `services.orangefs.server.servers`

URLs for storage server including port. The attribute names define the server alias.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  node1 = "tcp://node1:3334";
  node2 = "tcp://node2:3334";
}
```

**Declared in:** [nixos/modules/services/network-filesystems/orangefs/server.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/orangefs/server.nix)

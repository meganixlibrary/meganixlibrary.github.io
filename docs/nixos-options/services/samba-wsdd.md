---
title: "services.samba-wsdd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.samba-wsdd"
license: "MIT"
options: 10
---

# services.samba-wsdd

## `services.samba-wsdd.enable`

Whether to enable Web Services Dynamic Discovery host daemon. This enables (Samba) hosts, like your local NAS device, to be found by Web Service Discovery Clients like Windows .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.discovery`

Enable discovery operation mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.domain`

Set domain name (disables workgroup).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.extraOptions`

Additional wsdd options.

**Type:** `list of string`

**Default:**

```nix
[
  "--shortlog"
]
```

**Example:**

```nix
[
  "--verbose"
  "--no-http"
  "--ipv4only"
  "--no-host"
]
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.hoplimit`

Hop limit for multicast packets (default = 1).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.hostname`

Override (NetBIOS) hostname to be used (default hostname).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"FILESERVER"
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.interface`

Interface or address to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"eth0"
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.listen`

Listen on path or localhost port in discovery mode.

**Type:** `string`

**Default:**

```nix
"/run/wsdd/wsdd.sock"
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.openFirewall`

Whether to open the required firewall ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

## `services.samba-wsdd.workgroup`

Set workgroup name (default WORKGROUP).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"HOME"
```

**Declared in:** [nixos/modules/services/network-filesystems/samba-wsdd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/samba-wsdd.nix)

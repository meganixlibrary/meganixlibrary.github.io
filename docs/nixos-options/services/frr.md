---
title: "services.frr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.frr"
license: "MIT"
options: 63
---

# services.frr

## `services.frr.babeld.enable`

Whether to enable FRR babeld.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.babeld.extraOptions`

Extra options to be appended to the FRR babeld daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.babeld.options`

Options for the FRR babeld daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.bfdd.enable`

Whether to enable FRR bfdd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.bfdd.extraOptions`

Extra options to be appended to the FRR bfdd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.bfdd.options`

Options for the FRR bfdd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.bgpd.enable`

Whether to enable FRR bgpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.bgpd.extraOptions`

Extra options to be appended to the FRR bgpd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.bgpd.options`

Options for the FRR bgpd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.config`

FRR configuration statements.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  router rip
    network 10.0.0.0/8
  router ospf
    network 10.0.0.0/8 area 0
  router bgp 65001
    neighbor 10.0.0.1 remote-as 65001
''
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.configFile`

Configuration file to use for FRR. By default the NixOS generated files are used.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/frr/frr.conf"
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.eigrpd.enable`

Whether to enable FRR eigrpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.eigrpd.extraOptions`

Extra options to be appended to the FRR eigrpd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.eigrpd.options`

Options for the FRR eigrpd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.fabricd.enable`

Whether to enable FRR fabricd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.fabricd.extraOptions`

Extra options to be appended to the FRR fabricd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.fabricd.options`

Options for the FRR fabricd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.isisd.enable`

Whether to enable FRR isisd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.isisd.extraOptions`

Extra options to be appended to the FRR isisd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.isisd.options`

Options for the FRR isisd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ldpd.enable`

Whether to enable FRR ldpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ldpd.extraOptions`

Extra options to be appended to the FRR ldpd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ldpd.options`

Options for the FRR ldpd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.mgmtd.extraOptions`

Extra options to be appended to the FRR mgmtd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.mgmtd.options`

Options for the FRR mgmtd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.nhrpd.enable`

Whether to enable FRR nhrpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.nhrpd.extraOptions`

Extra options to be appended to the FRR nhrpd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.nhrpd.options`

Options for the FRR nhrpd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.openFilesLimit`

This is the maximum number of FD's that will be available. Use a reasonable value for your setup if you are expecting a large number of peers in say BGP.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
1024
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ospf6d.enable`

Whether to enable FRR ospf6d.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ospf6d.extraOptions`

Extra options to be appended to the FRR ospf6d daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ospf6d.options`

Options for the FRR ospf6d daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A ::1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ospfd.enable`

Whether to enable FRR ospfd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ospfd.extraOptions`

Extra options to be appended to the FRR ospfd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ospfd.options`

Options for the FRR ospfd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pathd.enable`

Whether to enable FRR pathd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pathd.extraOptions`

Extra options to be appended to the FRR pathd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pathd.options`

Options for the FRR pathd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pbrd.enable`

Whether to enable FRR pbrd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pbrd.extraOptions`

Extra options to be appended to the FRR pbrd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pbrd.options`

Options for the FRR pbrd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pim6d.enable`

Whether to enable FRR pim6d.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pim6d.extraOptions`

Extra options to be appended to the FRR pim6d daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pim6d.options`

Options for the FRR pim6d daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A ::1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pimd.enable`

Whether to enable FRR pimd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pimd.extraOptions`

Extra options to be appended to the FRR pimd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.pimd.options`

Options for the FRR pimd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ripd.enable`

Whether to enable FRR ripd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ripd.extraOptions`

Extra options to be appended to the FRR ripd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ripd.options`

Options for the FRR ripd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ripngd.enable`

Whether to enable FRR ripngd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ripngd.extraOptions`

Extra options to be appended to the FRR ripngd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.ripngd.options`

Options for the FRR ripngd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A ::1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.sharpd.enable`

Whether to enable FRR sharpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.sharpd.extraOptions`

Extra options to be appended to the FRR sharpd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.sharpd.options`

Options for the FRR sharpd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.staticd.extraOptions`

Extra options to be appended to the FRR staticd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.staticd.options`

Options for the FRR staticd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.vrrpd.enable`

Whether to enable FRR vrrpd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.vrrpd.extraOptions`

Extra options to be appended to the FRR vrrpd daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.vrrpd.options`

Options for the FRR vrrpd daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.zebra.extraOptions`

Extra options to be appended to the FRR zebra daemon options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

## `services.frr.zebra.options`

Options for the FRR zebra daemon.

**Type:** `list of string`

**Default:**

```nix
[
  "-A 127.0.0.1 -s 90000000"
]
```

**Declared in:** [nixos/modules/services/networking/frr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/frr.nix)

---
title: "services.gvpe"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gvpe"
license: "MIT"
options: 7
---

# services.gvpe

## `services.gvpe.enable`

Whether to enable gvpe.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gvpe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gvpe.nix)

## `services.gvpe.configFile`

GVPE config file, if already present

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/root/my-gvpe-conf"
```

**Declared in:** [nixos/modules/services/networking/gvpe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gvpe.nix)

## `services.gvpe.configText`

GVPE config contents

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  tcp-port = 655
  udp-port = 655
  mtu = 1480
  ifname = vpn0
  
  node = alpha
  hostname = alpha.example.org
  connect = always
  enable-udp = true
  enable-tcp = true
  on alpha if-up = if-up-0
  on alpha pid-file = /var/gvpe/gvpe.pid
''
```

**Declared in:** [nixos/modules/services/networking/gvpe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gvpe.nix)

## `services.gvpe.customIFSetup`

Additional commands to apply in ifup script

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/gvpe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gvpe.nix)

## `services.gvpe.ipAddress`

IP address to assign to GVPE interface

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/gvpe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gvpe.nix)

## `services.gvpe.nodename`

GVPE node name

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/gvpe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gvpe.nix)

## `services.gvpe.subnet`

IP subnet assigned to GVPE network

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"10.0.0.0/8"
```

**Declared in:** [nixos/modules/services/networking/gvpe.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gvpe.nix)

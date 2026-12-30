---
title: "services.unifi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.unifi"
license: "MIT"
options: 8
---

# services.unifi

## `services.unifi.enable`

Whether to enable UniFi controller service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

## `services.unifi.extraJvmOptions`

Set extra options to pass to the JVM.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
["-Xlog:gc"]
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

## `services.unifi.initialJavaHeapSize`

Set the initial heap size for the JVM in MB. If this option isn't set, the JVM will decide this value at runtime.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
1024
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

## `services.unifi.jrePackage`

Which Java runtime to use.

**Type:** `package`

**Default:**

```nix
unifiPackage.passthru.jrePackage
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

## `services.unifi.maximumJavaHeapSize`

Set the maximum heap size for the JVM in MB. If this option isn't set, the JVM will decide this value at runtime.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
4096
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

## `services.unifi.mongodbPackage`

The mongodb package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mongodb-7_0
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

## `services.unifi.openFirewall`

Whether or not to open the minimum required ports on the firewall.

This is necessary to allow firmware upgrades and device discovery to work. For remote login, you should additionally open (or forward) port 8443.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

## `services.unifi.unifiPackage`

The unifi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.unifi
```

**Declared in:** [nixos/modules/services/networking/unifi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/unifi.nix)

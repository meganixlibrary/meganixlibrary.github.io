---
title: "services.openiscsi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.openiscsi"
license: "MIT"
options: 8
---

# services.openiscsi

## `services.openiscsi.enable`

Whether to enable the openiscsi iscsi daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

## `services.openiscsi.enableAutoLoginOut`

Whether to enable automatic login and logout of all automatic targets. You probably do not want this .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

## `services.openiscsi.package`

The openiscsi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openiscsi
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

## `services.openiscsi.discoverPortal`

Portal to discover targets on

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

## `services.openiscsi.discoverType`

Target discovery type. Change this if you want to discover your targes via an iSNS server or use the targets provided via firmware settings. See `iscsiadm(8)`.

**Type:** `one of "st", "sendtargets", "isns", "fw"`

**Default:**

```nix
"sendtargets"
```

**Example:**

```nix
"sendtargets"
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

## `services.openiscsi.extraConfig`

Lines to append to default iscsid.conf

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

## `services.openiscsi.extraConfigFile`

Append an additional file's contents to /etc/iscsid.conf. Use a non-store path and store passwords in this file.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

## `services.openiscsi.name`

Name of this iscsi initiator

**Type:** `string`

**Example:**

```nix
"iqn.2020-08.org.linux-iscsi.initiatorhost:example"
```

**Declared in:** [nixos/modules/services/networking/iscsi/initiator.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/iscsi/initiator.nix)

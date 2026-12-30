---
title: "services.usbguard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.usbguard"
license: "MIT"
options: 13
---

# services.usbguard

## `services.usbguard.enable`

Whether to enable USBGuard daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.package`

The usbguard package to use.

**Type:** `package`

**Default:**

```nix
pkgs.usbguard
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.IPCAllowedGroups`

A list of groupnames that the daemon will accept IPC connections from.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "wheel"
]
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.IPCAllowedUsers`

A list of usernames that the daemon will accept IPC connections from.

**Type:** `list of string`

**Default:**

```nix
[
  "root"
]
```

**Example:**

```nix
[
  "root"
  "yourusername"
]
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.dbus.enable`

Whether to enable USBGuard dbus daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.deviceRulesWithPort`

Generate device specific rules including the "via-port" attribute.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.implicitPolicyTarget`

How to treat USB devices that don't match any rule in the policy. Target should be one of allow, block or reject (logically remove the device node from the system).

**Type:** `one of "allow", "block", "reject"`

**Default:**

```nix
"block"
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.insertedDevicePolicy`

How to treat USB devices that are already connected after the daemon starts. One of block, reject, apply-policy.

**Type:** `one of "block", "reject", "apply-policy"`

**Default:**

```nix
"apply-policy"
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.presentControllerPolicy`

How to treat USB controller devices that are already connected when the daemon starts. One of allow, block, reject, keep or apply-policy.

**Type:** `one of "allow", "block", "reject", "keep", "apply-policy"`

**Default:**

```nix
"keep"
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.presentDevicePolicy`

How to treat USB devices that are already connected when the daemon starts. Policy should be one of allow, block, reject, keep (keep whatever state the device is currently in) or apply-policy (evaluate the rule set for every present device).

**Type:** `one of "allow", "block", "reject", "keep", "apply-policy"`

**Default:**

```nix
"apply-policy"
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.restoreControllerDeviceState`

The USBGuard daemon modifies some attributes of controller devices like the default authorization state of new child device instances. Using this setting, you can control whether the daemon will try to restore the attribute values to the state before modification on shutdown.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.ruleFile`

This tells the USBGuard daemon which file to load as policy rule set.

The file can be changed manually or via the IPC interface assuming it has the right file permissions.

For more details see `usbguard-rules.conf(5)`.

**Type:** `null or absolute path`

**Default:**

```nix
"/var/lib/usbguard/rules.conf"
```

**Example:**

```nix
"/run/secrets/usbguard-rules"
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

## `services.usbguard.rules`

The USBGuard daemon will load this as the policy rule set. As these rules are NixOS managed they are immutable and can't be changed by the IPC interface.

If you do not set this option, the USBGuard daemon will load it's policy rule set from the option configured in `services.usbguard.ruleFile`.

Running `usbguard generate-policy` as root will generate a config for your currently plugged in devices.

For more details see `usbguard-rules.conf(5)`.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  allow with-interface equals { 08:*:* }
''
```

**Declared in:** [nixos/modules/services/security/usbguard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/usbguard.nix)

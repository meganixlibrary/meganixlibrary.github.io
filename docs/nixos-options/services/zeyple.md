---
title: "services.zeyple"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zeyple"
license: "MIT"
options: 6
---

# services.zeyple

## `services.zeyple.enable`

Whether to enable Zeyple, an utility program to automatically encrypt outgoing emails with GPG.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/zeyple.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/zeyple.nix)

## `services.zeyple.group`

Group to use to run Zeyple.

> **Note:** If left as the default value this group will automatically be created on system activation, otherwise the sysadmin is responsible for ensuring the user exists.

**Type:** `string`

**Default:**

```nix
"zeyple"
```

**Declared in:** [nixos/modules/services/mail/zeyple.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/zeyple.nix)

## `services.zeyple.keys`

List of public key files that will be imported by gpg.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/mail/zeyple.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/zeyple.nix)

## `services.zeyple.rotateLogs`

Whether to enable rotation of log files.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/zeyple.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/zeyple.nix)

## `services.zeyple.settings`

Zeyple configuration. refer to <https://github.com/infertux/zeyple/blob/master/zeyple/zeyple.conf.example> for details on supported values.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/zeyple.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/zeyple.nix)

## `services.zeyple.user`

User to run Zeyple as.

> **Note:** If left as the default value this user will automatically be created on system activation, otherwise the sysadmin is responsible for ensuring the user exists.

**Type:** `string`

**Default:**

```nix
"zeyple"
```

**Declared in:** [nixos/modules/services/mail/zeyple.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/zeyple.nix)

---
title: "services.exim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.exim"
license: "MIT"
options: 7
---

# services.exim

## `services.exim.enable`

Whether to enable the Exim mail transfer agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/exim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/exim.nix)

## `services.exim.package`

The exim package to use. This can be used to enable features such as LDAP or PAM support.

**Type:** `package`

**Default:**

```nix
pkgs.exim
```

**Declared in:** [nixos/modules/services/mail/exim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/exim.nix)

## `services.exim.config`

Verbatim Exim configuration. This should not contain exim_user, exim_group, exim_path, or spool_directory.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/mail/exim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/exim.nix)

## `services.exim.group`

Group to use when no root privileges are required.

**Type:** `string`

**Default:**

```nix
"exim"
```

**Declared in:** [nixos/modules/services/mail/exim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/exim.nix)

## `services.exim.queueRunnerInterval`

How often to spawn a new queue runner.

**Type:** `string`

**Default:**

```nix
"5m"
```

**Declared in:** [nixos/modules/services/mail/exim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/exim.nix)

## `services.exim.spoolDir`

Location of the spool directory of exim.

**Type:** `absolute path`

**Default:**

```nix
"/var/spool/exim"
```

**Declared in:** [nixos/modules/services/mail/exim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/exim.nix)

## `services.exim.user`

User to use when no root privileges are required. In particular, this applies when receiving messages and when doing remote deliveries. (Local deliveries run as various non-root users, typically as the owner of a local mailbox.) Specifying this value as root is not supported.

**Type:** `string`

**Default:**

```nix
"exim"
```

**Declared in:** [nixos/modules/services/mail/exim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/exim.nix)

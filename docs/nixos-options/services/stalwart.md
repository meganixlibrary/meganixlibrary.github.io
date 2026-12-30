---
title: "services.stalwart"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.stalwart"
license: "MIT"
options: 9
---

# services.stalwart

## `services.stalwart.enable`

Whether to enable the all-in-one collaboration and mail server, Stalwart.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.package`

The stalwart package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stalwart
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.credentials`

Credentials envs used to configure Stalwart secrets. These secrets can be accessed in configuration values with the macros such as `%{file:/run/credentials/stalwart.service/VAR_NAME}%`.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  user_admin_password = "/run/keys/stalwart_admin_password";
}
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.dataDir`

Data directory for stalwart

**Type:** `absolute path`

**Default:**

```nix
/var/lib/${if lib.versionOlder config.services.stalwart.stateVersion "26.05" then "stalwart-mail" else "stalwart"}
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.group`

Group ownership of service

**Type:** `string`

**Default:**

```nix
if lib.versionOlder config.services.stalwart.stateVersion "26.05" then "stalwart-mail" else "stalwart"
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.openFirewall`

Whether to open TCP firewall ports, which are specified in `services.stalwart.settings.server.listener` on all interfaces.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.settings`

Configuration options for the Stalwart server. See <https://stalw.art/docs/configuration> for available options.

By default, the module is configured to store everything locally.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.stateVersion`

The version of this module (=version of NixOS) when this module was first enabled on this particular machine, used to maintain compatibility with application data created on older versions of this module.

See [`system.stateVersion`](../system.md#systemstateversion) for details on the NixOS-global equivalent to this option.

**Type:** `string`

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

## `services.stalwart.user`

User ownership of service

**Type:** `string`

**Default:**

```nix
if lib.versionOlder config.services.stalwart.stateVersion "26.05" then "stalwart-mail" else "stalwart"
```

**Declared in:** [nixos/modules/services/mail/stalwart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/stalwart.nix)

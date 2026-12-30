---
title: "services.schleuder"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.schleuder"
license: "MIT"
options: 7
---

# services.schleuder

## `services.schleuder.enable`

Whether to enable Schleuder secure remailer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/schleuder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/schleuder.nix)

## `services.schleuder.enablePostfix`

Whether to enable automatic postfix integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/mail/schleuder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/schleuder.nix)

## `services.schleuder.extraSettingsFile`

YAML file to merge into the schleuder config at runtime. This can be used for secrets such as API keys.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/mail/schleuder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/schleuder.nix)

## `services.schleuder.listDefaults`

Default settings for lists (list-defaults.yml).

Check the [example configuration](https://0xacab.org/schleuder/schleuder/-/blob/master/etc/list-defaults.yml) for possible values.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/schleuder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/schleuder.nix)

## `services.schleuder.lists`

List of list addresses that should be handled by Schleuder.

Note that this is only handled by the postfix integration, and the setup of the lists, their members and their keys has to be performed separately via schleuder's API, using a tool such as schleuder-cli.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "widget-team@example.com"
  "security@example.com"
]
```

**Declared in:** [nixos/modules/services/mail/schleuder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/schleuder.nix)

## `services.schleuder.settings`

Settings for schleuder.yml.

Check the [example configuration](https://0xacab.org/schleuder/schleuder/blob/master/etc/schleuder.yml) for possible values.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/mail/schleuder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/schleuder.nix)

## `services.schleuder.settings.keyserver`

Key server from which to fetch and update keys.

Note that NixOS uses a different default from upstream, since the upstream default sks-keyservers.net is deprecated.

**Type:** `string`

**Default:**

```nix
"keys.openpgp.org"
```

**Declared in:** [nixos/modules/services/mail/schleuder.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/mail/schleuder.nix)

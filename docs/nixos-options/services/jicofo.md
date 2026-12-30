---
title: "services.jicofo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jicofo"
license: "MIT"
options: 9
---

# services.jicofo

## `services.jicofo.enable`

Whether to enable Jitsi Conference Focus - component of Jitsi Meet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.bridgeMuc`

JID of the internal MUC used to communicate with Videobridges.

**Type:** `string`

**Example:**

```nix
"jvbbrewery@internal.meet.example.org"
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.componentPasswordFile`

Path to file containing component secret.

**Type:** `string`

**Example:**

```nix
"/run/keys/jicofo-component"
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.config`

Contents of the `jicofo.conf` configuration file.

**Type:** `HOCON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  jicofo.bridge.max-bridge-participants = 42;
}
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.userDomain`

Domain part of the JID for XMPP user connection.

**Type:** `string`

**Example:**

```nix
"auth.meet.example.org"
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.userName`

User part of the JID for XMPP user connection.

**Type:** `string`

**Default:**

```nix
"focus"
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.userPasswordFile`

Path to file containing password for XMPP user connection.

**Type:** `string`

**Example:**

```nix
"/run/keys/jicofo-user"
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.xmppDomain`

Domain name of the XMMP server to which to connect as a component.

If null, `xmppHost` is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"meet.example.org"
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

## `services.jicofo.xmppHost`

Hostname of the XMPP server to connect to.

**Type:** `string`

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/jicofo.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jicofo.nix)

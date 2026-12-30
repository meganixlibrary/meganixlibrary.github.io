---
title: "services.jigasi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jigasi"
license: "MIT"
options: 11
---

# services.jigasi

## `services.jigasi.enable`

Whether to enable Jitsi Gateway to SIP - component of Jitsi Meet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.bridgeMuc`

JID of the internal MUC used to communicate with Videobridges.

**Type:** `string`

**Example:**

```nix
"jigasibrewery@internal.meet.example.org"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.componentPasswordFile`

Path to file containing component secret.

**Type:** `string`

**Example:**

```nix
"/run/keys/jigasi-component"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.config`

Contents of the \<filename>sip-communicator.properties\</filename> configuration file for jigasi.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "org.jitsi.jigasi.auth.URL" = "XMPP:jitsi-meet.example.com";
}
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.defaultJvbRoomName`

Name of the default JVB room that will be joined if no special header is included in SIP invite.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"siptest"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.environmentFile`

File containing environment variables to be passed to the jigasi service, in which secret tokens can be specified securely by defining values for \<literal>JIGASI_SIPUSER\</literal>, \<literal>JIGASI_SIPPWD\</literal>, \<literal>JIGASI_SIPSERVER\</literal> and \<literal>JIGASI_SIPPORT\</literal>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.userDomain`

Domain part of the JID for XMPP user connection.

**Type:** `string`

**Example:**

```nix
"internal.meet.example.org"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.userName`

User part of the JID for XMPP user connection.

**Type:** `string`

**Default:**

```nix
"callcontrol"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.userPasswordFile`

Path to file containing password for XMPP user connection.

**Type:** `string`

**Example:**

```nix
"/run/keys/jigasi-user"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.xmppDomain`

Domain name of the XMMP server to which to connect as a component.

If null, \<option>xmppHost\</option> is used.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"meet.example.org"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

## `services.jigasi.xmppHost`

Hostname of the XMPP server to connect to.

**Type:** `string`

**Example:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/networking/jigasi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jigasi.nix)

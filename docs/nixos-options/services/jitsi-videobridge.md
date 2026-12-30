---
title: "services.jitsi-videobridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jitsi-videobridge"
license: "MIT"
options: 16
---

# services.jitsi-videobridge

## `services.jitsi-videobridge.enable`

Whether to enable Jitsi Videobridge, a WebRTC compatible video router.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.colibriRestApi`

Whether to enable the private rest API for the COLIBRI control interface. Needed for monitoring jitsi, enabling scraping of the /colibri/stats endpoint.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.config`

Videobridge configuration.

See <https://github.com/jitsi/jitsi-videobridge/blob/master/jvb/src/main/resources/reference.conf> for default configuration with comments.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  videobridge = {
    ice.udp.port = 5000;
    websockets = {
      enabled = true;
      server-id = "jvb1";
    };
  };
}
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.extraProperties`

Additional Java properties passed to jitsi-videobridge.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.nat.harvesterAddresses`

Addresses of public STUN services to use to automatically find the public and local addresses of this Jitsi-Videobridge instance without the need for manual configuration.

This option is ignored if [`services.jitsi-videobridge.nat.localAddress`](#servicesjitsi-videobridgenatlocaladdress) and [`services.jitsi-videobridge.nat.publicAddress`](#servicesjitsi-videobridgenatpublicaddress) are set.

**Type:** `list of string`

**Default:**

```nix
[
  "stunserver.stunprotocol.org:3478"
  "stun.framasoft.org:3478"
  "meet-jit-si-turnrelay.jitsi.net:443"
]
```

**Example:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.nat.localAddress`

Local address to assume when running behind NAT.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"192.168.1.42"
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.nat.publicAddress`

Public address to assume when running behind NAT.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1.2.3.4"
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.openFirewall`

Whether to open ports in the firewall for the videobridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs`

XMPP servers to connect to.

See <https://github.com/jitsi/jitsi-videobridge/blob/master/doc/muc.md> for more information.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "localhost" = {
    hostName = "localhost";
    userName = "jvb";
    domain = "auth.xmpp.example.org";
    passwordFile = "/var/lib/jitsi-meet/videobridge-secret";
    mucJids = "jvbbrewery@internal.xmpp.example.org";
  };
}
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs.<name>.disableCertificateVerification`

Whether to skip validation of the server's certificate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs.<name>.domain`

Domain part of JID of the XMPP user, if it is different from hostName.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"auth.xmpp.example.org"
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs.<name>.hostName`

Hostname of the XMPP server to connect to. Name of the attribute set is used by default.

**Type:** `string`

**Example:**

```nix
"xmpp.example.org"
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs.<name>.mucJids`

JID of the MUC to join. JiCoFo needs to be configured to join the same MUC.

**Type:** `string`

**Example:**

```nix
"jvbbrewery@internal.xmpp.example.org"
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs.<name>.mucNickname`

Videobridges use the same XMPP account and need to be distinguished by the nickname (aka resource part of the JID). By default, system hostname is used.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs.<name>.passwordFile`

File containing the password for the user.

**Type:** `string`

**Example:**

```nix
"/run/keys/jitsi-videobridge-xmpp1"
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

## `services.jitsi-videobridge.xmppConfigs.<name>.userName`

User part of the JID.

**Type:** `string`

**Default:**

```nix
"jvb"
```

**Declared in:** [nixos/modules/services/networking/jitsi-videobridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jitsi-videobridge.nix)

---
title: "services.jitsi-meet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jitsi-meet"
license: "MIT"
options: 19
---

# services.jitsi-meet

## `services.jitsi-meet.enable`

Whether to enable Jitsi Meet - Secure, Simple and Scalable Video Conferences.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.caddy.enable`

Whether to enable caddy reverse proxy to expose jitsi-meet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.config`

Client-side web application settings that override the defaults in `config.js`.

See <https://github.com/jitsi/jitsi-meet/blob/master/config.js> for default configuration with comments.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  enableWelcomePage = false;
  defaultLang = "fi";
}
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.excalidraw.enable`

Whether to enable Excalidraw collaboration backend for Jitsi.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.excalidraw.port`

The port which the Excalidraw backend for Jitsi should listen to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3002
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.extraConfig`

Text to append to `config.js` web application config file.

Can be used to insert JavaScript logic to determine user's region in cascading bridges setup.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.hostName`

FQDN of the Jitsi Meet instance.

**Type:** `string`

**Example:**

```nix
"meet.example.org"
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.interfaceConfig`

Client-side web-app interface settings that override the defaults in `interface_config.js`.

See <https://github.com/jitsi/jitsi-meet/blob/master/interface_config.js> for default configuration with comments.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SHOW_JITSI_WATERMARK = false;
  SHOW_WATERMARK_FOR_GUESTS = false;
}
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.jibri.enable`

Whether to enable a Jibri instance and configure it to connect to Prosody.

Additional configuration is possible with `services.jibri`, and [`services.jibri.finalizeScript`](jibri.md#servicesjibrifinalizescript) is especially useful.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.jicofo.enable`

Whether to enable JiCoFo instance and configure it to connect to Prosody.

Additional configuration is possible with `services.jicofo`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.jigasi.enable`

Whether to enable jigasi instance and configure it to connect to Prosody.

Additional configuration is possible with \<option>services.jigasi\</option>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.nginx.enable`

Whether to enable nginx virtual host that will serve the javascript application and act as a proxy for the XMPP server. Further nginx configuration can be done by adapting `services.nginx.virtualHosts.<hostName>`. When this is enabled, ACME will be used to retrieve a TLS certificate by default. To disable this, set the `services.nginx.virtualHosts.<hostName>.enableACME` to `false` and if appropriate do the same for `services.nginx.virtualHosts.<hostName>.forceSSL`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.prosody.enable`

Whether to configure Prosody to relay XMPP messages between Jitsi Meet components. Turn this off if you want to configure it manually.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.prosody.allowners_muc`

Add module allowners, any user in chat is able to kick other. Usefull in jitsi-meet to kick ghosts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.prosody.lockdown`

Whether to disable Prosody features not needed by Jitsi Meet.

The default Prosody configuration assumes that it will be used as a general-purpose XMPP server rather than as a companion service for Jitsi Meet. This option reconfigures Prosody to only listen on localhost without support for TLS termination, XMPP federation or the file transfer proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.secureDomain.enable`

Whether to enable Authenticated room creation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.secureDomain.authentication`

The authentication type to be used by jitsi

**Type:** `string`

**Default:**

```nix
"internal_hashed"
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.videobridge.enable`

Jitsi Videobridge instance and configure it to connect to Prosody.

Additional configuration is possible with `services.jitsi-videobridge`

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

## `services.jitsi-meet.videobridge.passwordFile`

File containing password to the Prosody account for videobridge.

If `null`, a file with password will be generated automatically. Setting this option is useful if you plan to connect additional videobridges to the XMPP server.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/videobridge"
```

**Declared in:** [nixos/modules/services/web-apps/jitsi-meet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/jitsi-meet.nix)

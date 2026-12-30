---
title: "services.jibri"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jibri"
license: "MIT"
options: 19
---

# services.jibri

## `services.jibri.enable`

Whether to enable Jibri. Jibri must run on a host where [`services.jitsi-meet.enable`](jitsi-meet.md#servicesjitsi-meetenable) is enabled. It installs a system-wide Chromium policy that disables security warnings for every Chromium user.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.config`

Jibri configuration. See <https://github.com/jitsi/jibri/blob/master/src/main/resources/reference.conf> for default configuration with comments.

**Type:** `HOCON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.finalizeScript`

This script runs when jibri finishes recording a video of a conference.

**Type:** `absolute path`

**Default:**

```nix
pkgs.writeScript "finalize_recording.sh" ''''
#!/bin/sh

RECORDINGS_DIR=$1

echo "This is a dummy finalize script" > /tmp/finalize.out
echo "The script was invoked with recordings directory $RECORDINGS_DIR." >> /tmp/finalize.out
echo "You should put any finalize logic (renaming, uploading to a service" >> /tmp/finalize.out
echo "or storage provider, etc.) in this script" >> /tmp/finalize.out

exit 0
'''';
```

**Example:**

```nix
pkgs.writeScript "finalize_recording.sh" ''''
#!/bin/sh
RECORDINGS_DIR=$1
${pkgs.rclone}/bin/rclone copy $RECORDINGS_DIR RCLONE_REMOTE:jibri-recordings/ -v --log-file=/var/log/jitsi/jibri/recording-upload.txt
exit 0
'''';
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.ignoreCert`

Whether to enable the flag "--ignore-certificate-errors" for the Chromium browser opened by Jibri. Intended for use in automated tests or anywhere else where using a verified cert for Jitsi-Meet is not possible.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments`

XMPP servers to connect to.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
"jitsi-meet" = {
  xmppServerHosts = [ "localhost" ];
  xmppDomain = config.services.jitsi-meet.hostName;

  control.muc = {
    domain = "internal.${config.services.jitsi-meet.hostName}";
    roomName = "JibriBrewery";
    nickname = "jibri";
  };

  control.login = {
    domain = "auth.${config.services.jitsi-meet.hostName}";
    username = "jibri";
    passwordFile = "/var/lib/jitsi-meet/jibri-auth-secret";
  };

  call.login = {
    domain = "recorder.${config.services.jitsi-meet.hostName}";
    username = "recorder";
    passwordFile = "/var/lib/jitsi-meet/jibri-recorder-secret";
  };

  usageTimeout = "0";
  disableCertificateVerification = true;
  stripFromRoomDomain = "conference.";
};
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.call.login.domain`

The domain part of the JID for the recorder.

**Type:** `string`

**Example:**

```nix
"recorder.xmpp.example.org"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.call.login.passwordFile`

File containing the password for the user.

**Type:** `string`

**Example:**

```nix
"/run/keys/jibri-recorder-xmpp1"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.call.login.username`

User part of the JID for the recorder.

**Type:** `string`

**Default:**

```nix
"recorder"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.control.login.domain`

The domain part of the JID for this Jibri instance.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.control.login.passwordFile`

File containing the password for the user.

**Type:** `string`

**Example:**

```nix
"/run/keys/jibri-xmpp1"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.control.login.username`

User part of the JID.

**Type:** `string`

**Default:**

```nix
"jvb"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.control.muc.domain`

The domain part of the MUC to connect to for control.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.control.muc.nickname`

The nickname for this Jibri instance in the MUC.

**Type:** `string`

**Default:**

```nix
"jibri"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.control.muc.roomName`

The room name of the MUC to connect to for control.

**Type:** `string`

**Default:**

```nix
"JibriBrewery"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.disableCertificateVerification`

Whether to skip validation of the server's certificate.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.stripFromRoomDomain`

The prefix to strip from the room's JID domain to derive the call URL.

**Type:** `string`

**Default:**

```nix
"0"
```

**Example:**

```nix
"conference."
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.usageTimeout`

The duration that the Jibri session can be. A value of zero means indefinitely.

**Type:** `string`

**Default:**

```nix
"0"
```

**Example:**

```nix
"1 hour"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.xmppDomain`

The base XMPP domain.

**Type:** `string`

**Example:**

```nix
"xmpp.example.org"
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

## `services.jibri.xmppEnvironments.<name>.xmppServerHosts`

Hostnames of the XMPP servers to connect to.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "xmpp.example.org"
]
```

**Declared in:** [nixos/modules/services/networking/jibri/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/jibri/default.nix)

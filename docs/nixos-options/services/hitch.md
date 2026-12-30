---
title: "services.hitch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hitch"
license: "MIT"
options: 9
---

# services.hitch

## `services.hitch.enable`

Whether to enable Hitch Server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.backend`

The host and port Hitch connects to when receiving a connection in the form \[HOST\]:PORT

**Type:** `string`

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.ciphers`

The list of ciphers to use

**Type:** `string`

**Default:**

```nix
"EECDH+AESGCM:EDH+AESGCM:AES256+EECDH:AES256+EDH"
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.extraConfig`

Additional configuration lines

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.frontend`

The port and interface of the listen endpoint in the form \[HOST\]:PORT\[+CERT\].

**Type:** `string or list of string`

**Default:**

```nix
"[127.0.0.1]:443"
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.group`

The group to run as

**Type:** `string`

**Default:**

```nix
"hitch"
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.ocsp-stapling.enabled`

Whether to enable OCSP Stapling

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.pem-files`

PEM files to use

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

## `services.hitch.user`

The user to run as

**Type:** `string`

**Default:**

```nix
"hitch"
```

**Declared in:** [nixos/modules/services/web-servers/hitch/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/hitch/default.nix)

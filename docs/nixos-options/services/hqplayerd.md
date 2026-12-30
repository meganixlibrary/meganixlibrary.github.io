---
title: "services.hqplayerd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.hqplayerd"
license: "MIT"
options: 6
---

# services.hqplayerd

## `services.hqplayerd.enable`

Whether to enable HQPlayer Embedded.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/hqplayerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/hqplayerd.nix)

## `services.hqplayerd.auth.password`

Password used for HQPlayer's WebUI.

Without this you will need to manually create the credentials after first start by going to http://your.ip/8088/auth

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/hqplayerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/hqplayerd.nix)

## `services.hqplayerd.auth.username`

Username used for HQPlayer's WebUI.

Without this you will need to manually create the credentials after first start by going to http://your.ip/8088/auth

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/hqplayerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/hqplayerd.nix)

## `services.hqplayerd.config`

HQplayer daemon configuration, written to /etc/hqplayer/hqplayerd.xml.

Refer to share/doc/hqplayerd/readme.txt in the hqplayerd derivation for possible values.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/hqplayerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/hqplayerd.nix)

## `services.hqplayerd.licenseFile`

Path to the HQPlayer license key file.

Without this, the service will run in trial mode and restart every 30 minutes.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/audio/hqplayerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/hqplayerd.nix)

## `services.hqplayerd.openFirewall`

Opens ports needed for the WebUI and controller API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/hqplayerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/hqplayerd.nix)

---
title: "services.cryptpad"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cryptpad"
license: "MIT"
options: 15
---

# services.cryptpad

## `services.cryptpad.enable`

Whether to enable cryptpad.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.package`

The cryptpad package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cryptpad
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.configureNginx`

Configure Nginx as a reverse proxy for Cryptpad. Note that this makes some assumptions on your setup, and sets settings that will affect other virtualHosts running on your Nginx instance, if any. Alternatively you can configure a reverse-proxy of your choice.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings`

Cryptpad configuration settings. See <https://github.com/cryptpad/cryptpad/blob/main/config/config.example.js> for a more extensive reference documentation. Test your deployed instance through `https://<domain>/checkup/`.

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.adminKeys`

List of public signing keys of users that can access the admin panel

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "[cryptpad-user1@my.awesome.website/YZgXQxKR0Rcb6r6CmxHPdAGLVludrAF2lEnkbx1vVOo=]"
]
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.blockDailyCheck`

Disable telemetry. This setting is only effective if the 'Disable server telemetry' setting in the admin menu has been untouched, and will be ignored by cryptpad once that option is set either way. Note that due to the service confinement, just enabling the option in the admin menu will not be able to resolve DNS and fail; this setting must be set as well.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.httpAddress`

Address on which the Node.js server should listen

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.httpPort`

Port on which the Node.js server should listen

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.httpSafeOrigin`

Cryptpad sandbox URL

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://cryptpad-ui.example.com. Apparently optional but recommended."
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.httpUnsafeOrigin`

This is the URL that users will enter to load your instance

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://cryptpad.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.installMethod`

Install method is listed in telemetry if you agree to it through the consentToContact setting in the admin panel.

**Type:** `string`

**Default:**

```nix
"nixos"
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.logLevel`

Controls log level

**Type:** `string`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.logToStdout`

Controls whether log output should go to stdout of the systemd service

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.maxWorkers`

Number of child processes, defaults to number of cores available

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

## `services.cryptpad.settings.websocketPort`

Port for the websocket that needs to be separate

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3003
```

**Declared in:** [nixos/modules/services/web-apps/cryptpad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/cryptpad.nix)

---
title: "services.mjpg-streamer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mjpg-streamer"
license: "MIT"
options: 6
---

# services.mjpg-streamer

## `services.mjpg-streamer.enable`

Whether to enable mjpg-streamer webcam streamer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/mjpg-streamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mjpg-streamer.nix)

## `services.mjpg-streamer.package`

The mjpg-streamer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mjpg-streamer
```

**Declared in:** [nixos/modules/services/networking/mjpg-streamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mjpg-streamer.nix)

## `services.mjpg-streamer.group`

mjpg-streamer group name.

**Type:** `string`

**Default:**

```nix
"video"
```

**Declared in:** [nixos/modules/services/networking/mjpg-streamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mjpg-streamer.nix)

## `services.mjpg-streamer.inputPlugin`

Input plugin. See plugins documentation for more information.

**Type:** `string`

**Default:**

```nix
"input_uvc.so"
```

**Declared in:** [nixos/modules/services/networking/mjpg-streamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mjpg-streamer.nix)

## `services.mjpg-streamer.outputPlugin`

Output plugin. `@www@` is substituted for default mjpg-streamer www directory. See plugins documentation for more information.

**Type:** `string`

**Default:**

```nix
"output_http.so -w @www@ -n -p 5050"
```

**Declared in:** [nixos/modules/services/networking/mjpg-streamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mjpg-streamer.nix)

## `services.mjpg-streamer.user`

mjpg-streamer user name.

**Type:** `string`

**Default:**

```nix
"mjpg-streamer"
```

**Declared in:** [nixos/modules/services/networking/mjpg-streamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/mjpg-streamer.nix)

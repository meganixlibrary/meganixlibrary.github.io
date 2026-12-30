---
title: "services.linux-enable-ir-emitter"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.linux-enable-ir-emitter"
license: "MIT"
options: 3
---

# services.linux-enable-ir-emitter

## `services.linux-enable-ir-emitter.enable`

Whether to enable IR emitter hardware. Designed to be used with the Howdy facial authentication. After enabling the service, configure the emitter with `sudo linux-enable-ir-emitter configure`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/linux-enable-ir-emitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/linux-enable-ir-emitter.nix)

## `services.linux-enable-ir-emitter.package`

Package to use for the Linux Enable IR Emitter service.

**Type:** `package`

**Default:**

```nix
pkgs.linux-enable-ir-emitter
```

**Declared in:** [nixos/modules/services/misc/linux-enable-ir-emitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/linux-enable-ir-emitter.nix)

## `services.linux-enable-ir-emitter.device`

IR camera device to depend on. For example, for `/dev/video2` the value would be `video2`. Find this with the command `realpath /dev/v4l/by-path/<generated-driver-name>`.

**Type:** `string`

**Default:**

```nix
"video2"
```

**Declared in:** [nixos/modules/services/misc/linux-enable-ir-emitter.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/linux-enable-ir-emitter.nix)

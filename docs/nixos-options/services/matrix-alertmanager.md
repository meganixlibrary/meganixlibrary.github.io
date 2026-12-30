---
title: "services.matrix-alertmanager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matrix-alertmanager"
license: "MIT"
options: 11
---

# services.matrix-alertmanager

## `services.matrix-alertmanager.enable`

Whether to enable matrix-alertmanager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.package`

The matrix-alertmanager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.matrix-alertmanager
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.homeserverUrl`

URL of the Matrix homeserver to use.

**Type:** `string`

**Example:**

```nix
"https://matrix.example.com"
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.matrixRooms`

Combination of Alertmanager receiver(s) and rooms for the bot to join. Each Alertmanager receiver can be mapped to post to a matrix room.

Note, you must use a room ID and not a room alias/name. Room IDs start with a "!".

**Type:** `list of (submodule)`

**Example:**

```nix
[
  {
    receivers = [
      "receiver1"
      "receiver2"
    ];
    roomId = "!roomid@example.com";
  }
  {
    receivers = [
      "receiver3"
    ];
    roomId = "!differentroomid@example.com";
  }
]
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.matrixRooms.*.receivers`

List of receivers for this room

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.matrixRooms.*.roomId`

Matrix room ID

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.matrixUser`

Matrix user to use for the bot.

**Type:** `string`

**Example:**

```nix
"@alertmanageruser:example.com"
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.mention`

Makes the bot mention @room when posting an alert

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.port`

Port that matrix-alertmanager listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.secretFile`

File that contains a secret for the Alertmanager webhook.

**Type:** `absolute path not in the Nix store`

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

## `services.matrix-alertmanager.tokenFile`

File that contains a valid Matrix token for the Matrix user.

**Type:** `absolute path not in the Nix store`

**Declared in:** [nixos/modules/services/matrix/matrix-alertmanager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/matrix-alertmanager.nix)

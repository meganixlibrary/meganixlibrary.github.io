---
title: "services.fcron"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fcron"
license: "MIT"
options: 6
---

# services.fcron

## `services.fcron.enable`

Whether to enable the `fcron` daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/scheduling/fcron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/fcron.nix)

## `services.fcron.allow`

Users allowed to use fcrontab and fcrondyn (one name per line, `all` for everyone).

**Type:** `list of string`

**Default:**

```nix
[
  "all"
]
```

**Declared in:** [nixos/modules/services/scheduling/fcron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/fcron.nix)

## `services.fcron.deny`

Users forbidden from using fcron.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/scheduling/fcron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/fcron.nix)

## `services.fcron.maxSerialJobs`

Maximum number of serial jobs which can run simultaneously.

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/scheduling/fcron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/fcron.nix)

## `services.fcron.queuelen`

Number of jobs the serial queue and the lavg queue can contain.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/scheduling/fcron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/fcron.nix)

## `services.fcron.systab`

The "system" crontab contents.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/scheduling/fcron.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/scheduling/fcron.nix)

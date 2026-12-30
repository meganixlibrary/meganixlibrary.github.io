---
title: "services.jmusicbot"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.jmusicbot"
license: "MIT"
options: 3
---

# services.jmusicbot

## `services.jmusicbot.enable`

Whether to enable jmusicbot, a Discord music bot that's easy to set up and run yourself.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/jmusicbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jmusicbot.nix)

## `services.jmusicbot.package`

The jmusicbot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jmusicbot
```

**Declared in:** [nixos/modules/services/audio/jmusicbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jmusicbot.nix)

## `services.jmusicbot.stateDir`

The directory where config.txt and serversettings.json is saved. If left as the default value this directory will automatically be created before JMusicBot starts, otherwise the sysadmin is responsible for ensuring the directory exists with appropriate ownership and permissions. Untouched by the value of this option config.txt needs to be placed manually into this directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/jmusicbot/"
```

**Declared in:** [nixos/modules/services/audio/jmusicbot.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/jmusicbot.nix)

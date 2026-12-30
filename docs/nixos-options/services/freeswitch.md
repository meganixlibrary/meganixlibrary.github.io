---
title: "services.freeswitch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.freeswitch"
license: "MIT"
options: 5
---

# services.freeswitch

## `services.freeswitch.enable`

Whether to enable FreeSWITCH.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/freeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/freeswitch.nix)

## `services.freeswitch.enableReload`

Issue the `reloadxml` command to FreeSWITCH when configuration directory changes (instead of restart). See [FreeSWITCH documentation](https://freeswitch.org/confluence/display/FREESWITCH/Reloading) for more info. The configuration directory is exposed at `/etc/freeswitch`. See also `systemd.services.*.restartIfChanged`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/freeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/freeswitch.nix)

## `services.freeswitch.package`

The freeswitch package to use.

**Type:** `package`

**Default:**

```nix
pkgs.freeswitch
```

**Declared in:** [nixos/modules/services/misc/freeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/freeswitch.nix)

## `services.freeswitch.configDir`

Override file in FreeSWITCH config template directory. Each top-level attribute denotes a file path in the configuration directory, its value is the file path. See [FreeSWITCH documentation](https://freeswitch.org/confluence/display/FREESWITCH/Default+Configuration) for more info. Also check available templates in [FreeSWITCH repository](https://github.com/signalwire/freeswitch/tree/master/conf).

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "freeswitch.xml" = ./freeswitch.xml;
  "dialplan/default.xml" = pkgs.writeText "dialplan-default.xml" ''
    [xml lines]
  '';
}
```

**Declared in:** [nixos/modules/services/misc/freeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/freeswitch.nix)

## `services.freeswitch.configTemplate`

Configuration template to use. See available templates in [FreeSWITCH repository](https://github.com/signalwire/freeswitch/tree/master/conf). You can also set your own configuration directory.

**Type:** `absolute path`

**Default:**

```nix
"${config.services.freeswitch.package}/share/freeswitch/conf/vanilla"
```

**Example:**

```nix
"${config.services.freeswitch.package}/share/freeswitch/conf/minimal"
```

**Declared in:** [nixos/modules/services/misc/freeswitch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/freeswitch.nix)

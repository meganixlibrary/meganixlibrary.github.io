---
title: "services.bluemap"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bluemap"
license: "MIT"
options: 19
---

# services.bluemap

## `services.bluemap.enable`

Whether to enable bluemap.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.enableNginx`

Enable configuring a virtualHost for serving the bluemap webapp

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.enableRender`

Enable rendering

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.coreSettings`

Settings for the core.conf file, [see upstream docs](https://github.com/BlueMap-Minecraft/BlueMap/blob/master/common/src/main/resources/de/bluecolored/bluemap/config/core.conf).

**Type:** `open submodule of (HOCON value)`

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.coreSettings.data`

Folder for where bluemap stores its data

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/bluemap"
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.coreSettings.metrics`

Whether to enable Sending usage metrics containing the version of bluemap in use.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.defaultWorld`

The world used by the default map ruleset. If you configure your own maps you do not need to set this.

**Type:** `absolute path`

**Example:**

```nix
${config.services.minecraft.dataDir}/world
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.eula`

By changing this option to true you confirm that you own a copy of minecraft Java Edition, and that you agree to minecrafts EULA.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.host`

Domain on which nginx will serve the bluemap webapp

**Type:** `string`

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.maps`

Settings for files in `maps/`. If you define anything here you must define everything yourself. See the default for an example with good options for the different world types. For valid values [consult upstream docs](https://github.com/BlueMap-Minecraft/BlueMap/blob/master/common/src/main/resources/de/bluecolored/bluemap/config/maps/map.conf).

**Type:** `attribute set of (open submodule of (HOCON value))`

**Default:**

```nix
{
  "overworld" = {
    world = "${cfg.defaultWorld}";
    dimension = "minecraft:overworld";
    ambient-light = 0.1;
    cave-detection-ocean-floor = -5;
  };

  "nether" = {
    world = "${cfg.defaultWorld}";
    dimension = "minecraft:the_nether";
    sorting = 100;
    sky-color = "#290000";
    void-color = "#150000";
    ambient-light = 0.6;
    world-sky-light = 0;
    remove-caves-below-y = -10000;
    cave-detection-ocean-floor = -5;
    cave-detection-uses-block-light = true;
    max-y = 90;
  };

  "end" = {
    world = "${cfg.defaultWorld}";
    dimension = "minecraft:the_end";
    sorting = 200;
    sky-color = "#080010";
    void-color = "#080010";
    ambient-light = 0.6;
    world-sky-light = 0;
    remove-caves-below-y = -10000;
    cave-detection-ocean-floor = -5;
  };
};
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.maps.<name>.world`

Path to the world directory.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.onCalendar`

How often to trigger rendering the map, in the format of a systemd timer onCalendar configuration. See [`systemd.timer(5)`](https://www.freedesktop.org/software/systemd/man/systemd.timer.html).

**Type:** `string`

**Default:**

```nix
"*-*-* 03:10:00"
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.packs`

A set of resourcepacks, datapacks, and mods to extract resources from, loaded in alphabetical order.

**Type:** `attribute set of path in the Nix store`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.storage`

Where the rendered map will be stored. Unless you are doing something advanced you should probably leave this alone and configure webRoot instead. [See upstream docs](https://github.com/BlueMap-Minecraft/BlueMap/tree/master/common/src/main/resources/de/bluecolored/bluemap/config/storages)

**Type:** `attribute set of (open submodule of (HOCON value))`

**Default:**

```nix
{
  "file" = {
    root = "${config.services.bluemap.webRoot}/maps";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.storage.<name>.storage-type`

Type of storage config

**Type:** `one of "FILE", "SQL"`

**Default:**

```nix
"FILE"
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.webRoot`

The directory for saving and serving the webapp and the maps

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/bluemap/web"
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.webappSettings`

Settings for the webapp.conf file, see [upstream docs](https://github.com/BlueMap-Minecraft/BlueMap/blob/master/common/src/main/resources/de/bluecolored/bluemap/config/webapp.conf).

**Type:** `open submodule of (HOCON value)`

**Default:**

```nix
{
  enabled = true;
  webroot = config.services.bluemap.webRoot;
}
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.webserverSettings`

Settings for the webserver.conf file, usually not required. [See upstream docs](https://github.com/BlueMap-Minecraft/BlueMap/blob/master/common/src/main/resources/de/bluecolored/bluemap/config/webserver.conf).

**Type:** `open submodule of (HOCON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

## `services.bluemap.webserverSettings.enabled`

Enable bluemap's built-in webserver. Disabled by default in nixos for use of nginx directly.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/bluemap.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/bluemap.nix)

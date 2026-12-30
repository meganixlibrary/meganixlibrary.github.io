---
title: "services.voxtype"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/voxtype.html"
license: "MIT"
options: 8
---

# services.voxtype

## `services.voxtype.enable`

Whether to enable Voxtype speech-to-text daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

## `services.voxtype.package`

The voxtype package to use.

**Type:** `package`

**Default:**

```nix
pkgs.voxtype
```

**Example:**

```nix
pkgs.voxtype-vulkan
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

## `services.voxtype.environment`

Environment variables for the Voxtype user service.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

## `services.voxtype.extraArgs`

Extra command-line arguments passed to `voxtype daemon`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
]
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

## `services.voxtype.loadModels`

Downloads the listed models with `voxtype setup --download` before starting the daemon.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "base.en"
]
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

## `services.voxtype.settings`

Voxtype configuration written to `$XDG_CONFIG_HOME/voxtype/config.toml`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  output = {
    fallback_to_clipboard = true;
    mode = "type";
  };
  whisper = {
    language = "en";
    model = "base.en";
  };
}
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

## `services.voxtype.wayland.display`

Wayland display socket name to expose to the Voxtype user service.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"wayland-1"
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

## `services.voxtype.x11.display`

X11 display name to expose to the Voxtype user service.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
":0"
```

**Declared in:** [home-manager/modules/services/voxtype.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/voxtype.nix)

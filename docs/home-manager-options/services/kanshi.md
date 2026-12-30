---
title: "services.kanshi"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/kanshi.html"
license: "MIT"
options: 26
---

# services.kanshi

## `services.kanshi.enable`

Whether to enable kanshi, a Wayland daemon that automatically configures outputs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.package`

The kanshi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kanshi
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings`

Ordered list of directives. See kanshi(5) for information.

**Type:** `list of attribute-tagged union with choices: include, output, profile`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  { include = "path/to/included/files"; }
  { output.criteria = "eDP-1";
    output.scale = 2.0;
  }
  { profile.name = "undocked";
    profile.outputs = [
      {
        criteria = "eDP-1";
      }
    ];
  }
  { profile.name = "docked";
    profile.outputs = [
      {
        criteria = "eDP-1";
      }
      {
        criteria = "Some Company ASDF 4242";
        transform = "90";
      }
    ];
  }
]
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.include`

Include as another file from *path*. Expands shell syntax (see *wordexp*(3) for details).

**Type:** `string`

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output`

output attribute set.

**Type:** `submodule`

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.adaptiveSync`

Enables or disables adaptive synchronization (aka. Variable Refresh Rate).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.alias`

Defines an alias for the output

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"laptopMonitor"
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.criteria`

The criteria can either be an output name, an output description or "\*". The latter can be used to match any output.

On `sway(1)`, output names and descriptions can be obtained via `swaymsg -t get_outputs`.

**Type:** `string`

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.mode`

\<width>x\<height>\[@\<rate>\[Hz\]\]

Configures the specified output to use the specified mode. Modes are a combination of width and height (in pixels) and a refresh rate (in Hz) that your display can be configured to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1920x1080@60Hz"
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.position`

\<x>,\<y>

Places the output at the specified position in the global coordinates space.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1600,0"
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.scale`

Scales the output by the specified scale factor.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
2.0
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.status`

Enables or disables the specified output.

**Type:** `null or one of "enable", "disable"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.output.transform`

Sets the output transform.

**Type:** `null or one of "normal", "90", "180", "270", "flipped", "flipped-90", "flipped-180", "flipped-270"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile`

profile attribute set.

**Type:** `submodule`

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.exec`

Commands executed after the profile is successfully applied. Note that if you provide multiple commands, they will be executed asynchronously with no guaranteed ordering.

**Type:** `(list of string) or string convertible to it`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"[ \${pkg.sway}/bin/swaymsg workspace 1, move workspace to eDP-1 ]"
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.name`

Profile name

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs`

Outputs configuration.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.adaptiveSync`

Enables or disables adaptive synchronization (aka. Variable Refresh Rate).

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.alias`

Defines an alias for the output

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"laptopMonitor"
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.criteria`

The criteria can either be an output name, an output description or "\*". The latter can be used to match any output.

On `sway(1)`, output names and descriptions can be obtained via `swaymsg -t get_outputs`.

**Type:** `string`

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.mode`

\<width>x\<height>\[@\<rate>\[Hz\]\]

Configures the specified output to use the specified mode. Modes are a combination of width and height (in pixels) and a refresh rate (in Hz) that your display can be configured to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1920x1080@60Hz"
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.position`

\<x>,\<y>

Places the output at the specified position in the global coordinates space.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"1600,0"
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.scale`

Scales the output by the specified scale factor.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Example:**

```nix
2.0
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.status`

Enables or disables the specified output.

**Type:** `null or one of "enable", "disable"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.settings.*.profile.outputs.*.transform`

Sets the output transform.

**Type:** `null or one of "normal", "90", "180", "270", "flipped", "flipped-90", "flipped-180", "flipped-270"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

## `services.kanshi.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Declared in:** [home-manager/modules/services/kanshi.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/kanshi.nix)

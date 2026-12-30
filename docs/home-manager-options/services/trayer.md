---
title: "services.trayer"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/trayer.html"
license: "MIT"
options: 3
---

# services.trayer

## `services.trayer.enable`

Whether to enable trayer, the lightweight GTK2+ systray for UNIX desktops.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/trayer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/trayer.nix)

## `services.trayer.package`

The trayer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.trayer
```

**Declared in:** [home-manager/modules/services/trayer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/trayer.nix)

## `services.trayer.settings`

Trayer configuration as a set of attributes. Further details can be found in [trayer's README](https://github.com/sargon/trayer-srg/blob/master/README).

- `SetDockType`

  boolean (default: `true`)

- `SetPartialStrut`

  boolean (default: `true`)

- `align`

  one of "left", "right", "center" (default: `"center"`)

- `alpha`

  signed integer (default: `127`)

- `distance`

  signed integer (default: `0`)

- `distancefrom`

  one of "left", "right", "top", "bottom" (default: `"top"`)

- `edge`

  one of "left", "right", "top", "bottom", "none" (default: `"bottom"`)

- `expand`

  boolean (default: `true`)

- `height`

  signed integer (default: `26`)

- `heighttype`

  one of "request", "pixel" (default: `"pixel"`)

- `iconspacing`

  signed integer (default: `0`)

- `margin`

  signed integer (default: `0`)

- `monitor`

  unsigned integer, meaning >=0, or value "primary" (singular enum) (default: `0`)

- `padding`

  signed integer (default: `0`)

- `tint`

  string (default: `"0xFFFFFFFF"`)

- `transparent`

  boolean (default: `false`)

- `width`

  signed integer (default: `100`)

- `widthtype`

  one of "request", "pixel", "percent" (default: `"percent"`)

**Type:** `attribute set of (null or string or boolean or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  SetDockType = true;
  edge = "top";
  padding = 6;
  tint = "0x282c34";
}
```

**Declared in:** [home-manager/modules/services/trayer.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/trayer.nix)

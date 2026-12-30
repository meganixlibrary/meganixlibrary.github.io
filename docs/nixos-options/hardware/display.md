---
title: "hardware.display"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.display"
license: "MIT"
options: 7
---

# hardware.display

## `hardware.display.edid.enable`

Enables handling of EDID files

**Type:** `boolean`

**Default:**

```nix
config.hardware.display.edid.packages != null
```

**Declared in:** [nixos/modules/services/hardware/display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/display.nix)

## `hardware.display.edid.packages`

List of packages containing EDID binary files at `$out/lib/firmware/edid`. Such files will be available for use in `drm.edid_firmware` kernel parameter as `edid/<filename>`.

You can craft one directly here or use sibling options `linuxhw` and `modelines`.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  (pkgs.runCommand "edid-custom" {} ''
    mkdir -p "$out/lib/firmware/edid"
    base64 -d > "$out/lib/firmware/edid/custom1.bin" <<'EOF'
    <insert your base64 encoded EDID file here `base64 < /sys/class/drm/card0-.../edid`>
    EOF
  '')
]
```

**Declared in:** [nixos/modules/services/hardware/display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/display.nix)

## `hardware.display.edid.linuxhw`

Exposes EDID files from users-sourced database at <https://github.com/linuxhw/EDID>

Attribute names will be mapped to EDID filenames `<NAME>.bin`.

Attribute values are lists of `awk` regexp patterns that (together) must match exactly one line in either of:

- [AnalogDisplay.md](https://raw.githubusercontent.com/linuxhw/EDID/master/AnalogDisplay.md)
- [DigitalDisplay.md](https://raw.githubusercontent.com/linuxhw/EDID/master/DigitalDisplay.md)

There is no universal way of locating your device config, but here are some practical tips:

1.  locate your device:

- find your model number (second column)
- locate manufacturer (first column) and go through the list manually

2.  narrow down results using other columns until there is only one left:

- `Name` column
- production date (`Made` column)
- resolution `Res`
- screen diagonal (`Inch` column)
- as a last resort use `ID` from the last column

**Type:** `attribute set of list of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  PG278Q_2014 = [ "PG278Q" "2014" ];
}
```

**Declared in:** [nixos/modules/services/hardware/display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/display.nix)

## `hardware.display.edid.modelines`

Attribute set of XFree86 Modelines automatically converted and exposed as `edid/<name>.bin` files in initrd. See for more information:

- <https://en.wikipedia.org/wiki/XFree86_Modeline>

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "PG278Q_60" = "    241.50   2560 2608 2640 2720   1440 1443 1448 1481   -hsync +vsync";
  "PG278Q_120" = "   497.75   2560 2608 2640 2720   1440 1443 1448 1525   +hsync -vsync";
  "U2711_60" = "     241.50   2560 2600 2632 2720   1440 1443 1448 1481   -hsync +vsync";
}
```

**Declared in:** [nixos/modules/services/hardware/display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/display.nix)

## `hardware.display.outputs`

Hardware/kernel-level configuration of specific outputs.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  edid.modelines."PG278Q_60" = "241.50   2560 2608 2640 2720   1440 1443 1448 1481   -hsync +vsync";
  outputs."DP-1".edid = "PG278Q_60.bin";
  outputs."DP-1".mode = "e";
}
```

**Declared in:** [nixos/modules/services/hardware/display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/display.nix)

## `hardware.display.outputs.<name>.edid`

An EDID filename to be used for configured display, as in `edid/<filename>`. See for more information:

- `hardware.display.edid.packages`
- <https://wiki.archlinux.org/title/Kernel_mode_setting#Forcing_modes_and_EDID>

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/display.nix)

## `hardware.display.outputs.<name>.mode`

A `video` kernel parameter (framebuffer mode) configuration for the specific output:

```
<xres>x<yres>[M][R][-<bpp>][@<refresh>][i][m][eDd]
```

See for more information:

- <https://docs.kernel.org/fb/modedb.html>
- <https://wiki.archlinux.org/title/Kernel_mode_setting#Forcing_modes>

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"e"
```

**Declared in:** [nixos/modules/services/hardware/display.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/display.nix)

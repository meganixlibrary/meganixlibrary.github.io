---
title: "hardware.trackpoint"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.trackpoint"
license: "MIT"
options: 18
---

# hardware.trackpoint

## `hardware.trackpoint.enable`

Enable sensitivity and speed configuration for trackpoints.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.device`

The device name of the trackpoint. You can check with xinput. Some newer devices (example x1c6) use "TPPS/2 Elan TrackPoint".

**Type:** `string`

**Default:**

```nix
"TPPS/2 IBM TrackPoint"
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.draghys`

The drag hysteresis controls how hard it is to drag with z-axis pressed.

**Type:** `signed integer`

**Default:**

```nix
255
```

**Example:**

```nix
200
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.drift_time`

This parameter controls the period of time to test for a 'hands off' condition (i.e. when no force is applied) before a drift (noise) calibration occurs.

IBM Trackpoints have a feature to compensate for drift by recalibrating themselves periodically. By default, if for 0.5 seconds there is no change in position, it's used as the new zero. This duration is too low. Often, the calibration happens when the trackpoint is in fact being used.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Example:**

```nix
100
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.emulateWheel`

Enable scrolling while holding the middle mouse button.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.ext_dev`

Disable or enable external pointing device.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.fakeButtons`

Switch to "bare" PS/2 mouse support in case Trackpoint buttons are not recognized properly. This can happen for example on models like the L430, T450, T450s, on which the Trackpoint buttons are actually a part of the Synaptics touchpad.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.inertia`

Negative inertia factor. High values cause the cursor to snap backward when the trackpoint is released.

**Type:** `signed integer`

**Default:**

```nix
6
```

**Example:**

```nix
10
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.jenks`

Minimum curvature in degrees required to generate a double click without a release.

**Type:** `signed integer`

**Default:**

```nix
135
```

**Example:**

```nix
100
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.mindrag`

Minimum amount of force needed to trigger dragging.

**Type:** `signed integer`

**Default:**

```nix
20
```

**Example:**

```nix
30
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.press_to_select`

Setting this to true will enable the Press to Select functions like tapping the control stick to simulate a left click, and setting false will disable it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.reach`

Backup range for z-axis press.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Example:**

```nix
20
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.sensitivity`

Trackpoint sensitivity.

**Type:** `signed integer`

**Default:**

```nix
128
```

**Example:**

```nix
255
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.skipback`

When the skipback bit is set, backup cursor movement during releases from drags will be suppressed. The default value for this bit is 0.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.speed`

Speed of the trackpoint cursor.

**Type:** `signed integer`

**Default:**

```nix
97
```

**Example:**

```nix
255
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.thresh`

Minimum value for z-axis force required to trigger a press or release, relative to the running average.

**Type:** `signed integer`

**Default:**

```nix
8
```

**Example:**

```nix
10
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.upthresh`

The offset from the running average required to generate a select (click) on z-axis on release.

**Type:** `signed integer`

**Default:**

```nix
255
```

**Example:**

```nix
250
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

## `hardware.trackpoint.ztime`

This attribute determines how sharp a press has to be in order to be recognized.

**Type:** `signed integer`

**Default:**

```nix
38
```

**Example:**

```nix
50
```

**Declared in:** [nixos/modules/tasks/trackpoint.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/trackpoint.nix)

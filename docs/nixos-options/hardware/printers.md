---
title: "hardware.printers"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.printers"
license: "MIT"
options: 13
---

# hardware.printers

## `hardware.printers.ensureClasses`

Will ensure that the given CUPS classes are configured as declared. Please note that it is possible for some users to temporarily override these properties. If those changes conflict with this configuration, the configuration will take precedence and override them at boot and when a rebuild is applied. This configuration will not delete any classes that have been removed from the list. In order to list classes you can use `lpstat -c`. It will list any classes without members as having a member titled `unknown`. Print jobs to empty classes will silently fail. In order to remove a class, run `lpadmin -x <class name>`. Classes can still be added manually. For more on classes see <https://www.cups.org/doc/admin.html#CLASSES>, or `lpadmin(8)`.

**Type:** `attribute set of (submodule)`

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensureClasses.<name>.classes`

A list of classes to include in this class.

> **Note:** CUPS itself does not support nested classes. Any classes will simply have all of their member printers added to this class in a recursive manner. This is an abstraction that serves the purpose of convenience and expressiveness, not a 1:1 mapping on top of CUPS.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensureClasses.<name>.description`

Optional human-readable description

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Printers that support color printing"
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensureClasses.<name>.location`

Optional human-readable location

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Workroom"
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensureClasses.<name>.printers`

A list of printers included in this class. Note that all printers in this list must also be present in config.hardware.printers.ensurePrinters. Specifying a symblic name here that does not match any of those printers is considered a hard error.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "BrotherHL_Workroom"
  "EpsonColor_Basement"
]
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensureDefaultPrinter`

Ensures the named printer is the default CUPS printer / printer queue.

**Type:** `null or printable string without spaces, # and /`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensurePrinters`

Will regularly ensure that the given CUPS printers are configured as declared here. If a printer's options are manually changed afterwards, they will be overwritten eventually. This option will never delete any printer, even if removed from this list. You can check existing printers with `lpstat -s` and remove printers with `lpadmin -x <printer-name>`. Printers not listed here can still be manually configured.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensurePrinters.*.description`

Optional human-readable description.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Brother HL-5140"
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensurePrinters.*.deviceUri`

How to reach the printer. `lpinfo -v` shows a list of supported device URIs and schemes.

**Type:** `string`

**Example:**

```nix
"ipp://printserver.local/printers/BrotherHL_Workroom"
"usb://HP/DESKJET%20940C?serial=CN16E6C364BH"
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensurePrinters.*.location`

Optional human-readable location.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Workroom"
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensurePrinters.*.model`

Location of the ppd driver file for the printer. `lpinfo -m` shows a list of supported models.

**Type:** `string`

**Example:**

```nix
"gutenprint.${lib.versions.majorMinor (lib.getVersion pkgs.gutenprint)}://brother-hl-5140/expert"
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensurePrinters.*.name`

Name of the printer / printer queue. May contain any printable characters except "/", "#", and space.

**Type:** `printable string without spaces, # and /`

**Example:**

```nix
"BrotherHL_Workroom"
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

## `hardware.printers.ensurePrinters.*.ppdOptions`

Sets PPD options for the printer. `lpoptions [-p printername] -l` shows supported PPD options for the given printer.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Duplex = "DuplexNoTumble";
  PageSize = "A4";
}
```

**Declared in:** [nixos/modules/hardware/printers.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/printers.nix)

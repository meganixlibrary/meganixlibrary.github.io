---
title: "services.acpid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.acpid"
license: "MIT"
options: 8
---

# services.acpid

## `services.acpid.enable`

Whether to enable the ACPI daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

## `services.acpid.acEventCommands`

Shell commands to execute on an ac_adapter.\* event.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

## `services.acpid.handlers`

Event handlers.

> **Note:** Handler can be a single command.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ac-power = {
    action = ''
      vals=($1)  # space separated string to array of multiple values
      case ''${vals[3]} in
          00000000)
              echo unplugged >> /tmp/acpi.log
              ;;
          00000001)
              echo plugged in >> /tmp/acpi.log
              ;;
          *)
              echo unknown >> /tmp/acpi.log
              ;;
      esac
    '';
    event = "ac_adapter/*";
  };
}
```

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

## `services.acpid.handlers.<name>.action`

Shell commands to execute when the event is triggered.

**Type:** `strings concatenated with "\n"`

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

## `services.acpid.handlers.<name>.event`

Event type.

**Type:** `string`

**Example:**

```nix
"button/power.*" "button/lid.*" "ac_adapter.*" "button/mute.*" "button/volumedown.*" "cd/play.*" "cd/next.*"
```

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

## `services.acpid.lidEventCommands`

Shell commands to execute on a button/lid.\* event.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

## `services.acpid.logEvents`

Log all event activity.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

## `services.acpid.powerEventCommands`

Shell commands to execute on a button/power.\* event.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/hardware/acpid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/acpid.nix)

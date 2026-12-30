---
title: "services.bonsaid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bonsaid"
license: "MIT"
options: 10
---

# services.bonsaid

## `services.bonsaid.enable`

Whether to enable bonsaid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.package`

The bonsai package to use.

**Type:** `package`

**Default:**

```nix
pkgs.bonsai
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.configFile`

Path to a .json file specifying the state transitions. You don't need to set this unless you prefer to provide the json file yourself instead of using the `settings` option.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.extraFlags`

Extra flags to pass to `bonsaid`, such as `[ "-v" ]` to enable verbose logging.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.settings`

State transition definitions. See the upstream [README](https://git.sr.ht/~stacyharper/bonsai) for extended documentation and a more complete example.

**Type:** `list of (open submodule of (JSON value))`

**Example:**

```nix
[
  {
    event_name = "power_button_pressed";
    transitions = [
      {
        delay_duration = 600000000;
        transitions = [
          {
            command = [
              "swaymsg"
              "--"
              "output"
              "*"
              "power"
              "off"
            ];
            transitions = [ ];
            type = "exec";
          }
        ];
        type = "delay";
      }
      {
        event_name = "power_button_released";
        transitions = [ ];
        type = "event";
      }
    ];
    type = "event";
  }
]
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.settings.*.command`

Command to run when this transition is taken. This is executed inline by `bonsaid` and blocks handling of any other events until completion. To perform the command asynchronously, specify it like `[ "setsid" "-f" "my-command" ]`.

Only effects transitions with `type = "exec"`.

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.settings.*.delay_duration`

Nanoseconds to wait after the previous state change before performing this transition. This can be placed at the same level as a `type = "event"` transition to achieve a timeout mechanism.

Only effects transitions with `type = "delay"`.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.settings.*.event_name`

Name of the event which should trigger this transition when received by `bonsaid`. Events are sent to `bonsaid` by running `bonsaictl -e <event_name>`.

Only effects transitions with `type = "event"`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.settings.*.transitions`

List of transitions out of this state. If left empty, then this state is considered a terminal state and entering it will trigger an immediate transition back to the root state (after processing side effects).

**Type:** `list of (open submodule of (JSON value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

## `services.bonsaid.settings.*.type`

Type of transition. Determines how bonsaid interprets the other options in this transition.

**Type:** `one of "delay", "event", "exec"`

**Declared in:** [nixos/modules/services/desktops/bonsaid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/bonsaid.nix)

---
title: "programs.miriway"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.miriway"
license: "MIT"
options: 3
---

# programs.miriway

## `programs.miriway.enable`

Whether to enable Miriway, a Mir based Wayland compositor. You can manually launch Miriway by executing "exec miriway" on a TTY, or launch it from a display manager. Copy /etc/xdg/xdg-miriway/miriway-shell.config to ~/.config/miriway-shell.config and /etc/xdg/xdg-miriway/miriway-shell.settings to ~/.config/miriway-shell.settings to modify the system-wide configuration on a per-user basis. See <https://github.com/Miriway/Miriway>, and "miriway --help" for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/miriway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/miriway.nix)

## `programs.miriway.config`

Contents of system-wide miriway-shell.config. See Miriway's configuration documentation for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  x11-window-title=Miriway (Mir-on-X)
  idle-timeout=600
''
```

**Example:**

```nix
''
  idle-timeout=300
  add-wayland-extensions=all
  
  shell-component=waybar
  shell-component=wbg Pictures/wallpaper
''
```

**Declared in:** [nixos/modules/programs/miriway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/miriway.nix)

## `programs.miriway.settings`

Contents of system-wide miriway-shell.settings. See Miriway's configuration documentation for details.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  command_ctrl_alt=t:miriway-terminal # Default "terminal emulator finder"
  
  command_meta=Left:@dock-left
  command_meta=Right:@dock-right
  command_meta=Space:@toggle-maximized
  command_meta=Home:@workspace-begin
  command_meta=End:@workspace-end
  command_meta=Page_Up:@workspace-up
  command_meta=Page_Down:@workspace-down
  command_ctrl_alt=BackSpace:@exit
''
```

**Example:**

```nix
''
  command_ctrl_alt=t:weston-terminal
  command_shell_meta=a:synapse
  
  command_meta=Left:@dock-left
  command_meta=Right:@dock-right
  command_meta=Space:@toggle-maximized
  command_meta=Home:@workspace-begin
  command_meta=End:@workspace-end
  command_meta=Page_Up:@workspace-up
  command_meta=Page_Down:@workspace-down
  command_ctrl_alt=BackSpace:@exit
''
```

**Declared in:** [nixos/modules/programs/miriway.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/miriway.nix)

---
title: "services.sxhkd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/sxhkd.html"
license: "MIT"
options: 5
---

# services.sxhkd

## `services.sxhkd.enable`

Whether to enable simple X hotkey daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/sxhkd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sxhkd.nix)

## `services.sxhkd.package`

The sxhkd package to use. containing the sxhkd executable

**Type:** `package`

**Default:**

```nix
pkgs.sxhkd
```

**Declared in:** [home-manager/modules/services/sxhkd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sxhkd.nix)

## `services.sxhkd.extraConfig`

Additional configuration to add.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
super + {_,shift +} {1-9,0}
  i3-msg {workspace,move container to workspace} {1-10}
```

**Declared in:** [home-manager/modules/services/sxhkd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sxhkd.nix)

## `services.sxhkd.extraOptions`

Command line arguments to invoke `sxhkd` with.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-m 1"
]
```

**Declared in:** [home-manager/modules/services/sxhkd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sxhkd.nix)

## `services.sxhkd.keybindings`

An attribute set that assigns hotkeys to commands.

**Type:** `attribute set of (null or string or absolute path)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "super + shift + {r,c}" = "i3-msg {restart,reload}";
  "super + {s,w}"         = "i3-msg {stacking,tabbed}";
  "super + F1"            = pkgs.writeShellScript "script" "echo $USER";
}
```

**Declared in:** [home-manager/modules/services/sxhkd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sxhkd.nix)

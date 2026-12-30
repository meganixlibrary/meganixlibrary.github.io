---
title: "programs.waylogout"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/waylogout.html"
license: "MIT"
options: 3
---

# programs.waylogout

## `programs.waylogout.enable`

Whether or not to enable waylogout.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/waylogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waylogout.nix)

## `programs.waylogout.package`

The waylogout package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.waylogout
```

**Declared in:** [home-manager/modules/programs/waylogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waylogout.nix)

## `programs.waylogout.settings`

Default arguments to `waylogout`. An empty set disables configuration generation.

**Type:** `attribute set of (boolean or floating point number or signed integer or absolute path or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  color = "808080";
  effect-blur = "7x4";
  poweroff-command = "systemctl poweroff";
  reboot-command = "systemctl reboot";
  scaling = "fit";
  screenshots = true;
}
```

**Declared in:** [home-manager/modules/programs/waylogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/waylogout.nix)

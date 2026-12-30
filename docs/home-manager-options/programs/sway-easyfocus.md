---
title: "programs.sway-easyfocus"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sway-easyfocus.html"
license: "MIT"
options: 3
---

# programs.sway-easyfocus

## `programs.sway-easyfocus.enable`

Whether to enable sway-easyfocus.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sway-easyfocus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sway-easyfocus.nix)

## `programs.sway-easyfocus.package`

The sway-easyfocus package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.sway-easyfocus
```

**Declared in:** [home-manager/modules/programs/sway-easyfocus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sway-easyfocus.nix)

## `programs.sway-easyfocus.settings`

Configuration settings for sway-easyfocus. All available options can be found here: <https://github.com/edzdez/sway-easyfocus?tab=readme-ov-file#config-file>.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  chars = "fjghdkslaemuvitywoqpcbnxz";
  focused_background_color = "285577";
  focused_background_opacity = 1.0;
  focused_text_color = "ffffff";
  font_family = "monospace";
  font_size = "medium";
  font_weight = "bold";
  window_background_color = "d1f21";
  window_background_opacity = 0.2;
}
```

**Declared in:** [home-manager/modules/programs/sway-easyfocus.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sway-easyfocus.nix)

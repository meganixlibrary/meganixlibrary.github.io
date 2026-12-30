---
title: "programs.swayimg"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/swayimg.html"
license: "MIT"
options: 3
---

# programs.swayimg

## `programs.swayimg.enable`

Whether to enable swayimg.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/swayimg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayimg.nix)

## `programs.swayimg.package`

The swayimg package to use.

**Type:** `package`

**Default:**

```nix
pkgs.swayimg
```

**Declared in:** [home-manager/modules/programs/swayimg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayimg.nix)

## `programs.swayimg.initLua`

Configuration written to `$XDG_CONFIG_HOME/swayimg/init.lua`.

See <https://github.com/artemsen/swayimg/blob/master/CONFIG.md> for documentation.

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
swayimg.text.set_size(32)
swayimg.text.set_foreground(0xffff0000)

swayimg.viewer.set_default_scale("fill")

swayimg.gallery.on_key("Delete", function()
  local image = swayimg.gallery.get_image()
  os.remove(image.path)
end)
```

**Declared in:** [home-manager/modules/programs/swayimg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/swayimg.nix)

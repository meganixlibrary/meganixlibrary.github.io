---
title: "services.nvibrant"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/nvibrant.html"
license: "MIT"
options: 4
---

# services.nvibrant

## `services.nvibrant.enable`

Whether to enable nvibrant.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/nvibrant.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/nvibrant.nix)

## `services.nvibrant.package`

The nvibrant package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nvibrant
```

**Declared in:** [home-manager/modules/services/nvibrant.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/nvibrant.nix)

## `services.nvibrant.dithering`

Whether to enable or disable dithering for your monitor(s).

Values should match the order of physical ports on your GPU. If a null value is passed, nvibrant will default to false (even if a device is connected at that port).

If you have multiple GPUs, you can pass a list of lists in order of device.

**Type:** `list of (null or boolean or value "auto" (singular enum) or list of (null or boolean or value "auto" (singular enum)))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  true   # HDMI
  null   # DP1
  false  # DP2
]
```

**Declared in:** [home-manager/modules/services/nvibrant.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/nvibrant.nix)

## `services.nvibrant.vibrancy`

The vibrancy level for your monitor(s).

Values should match the order of physical ports on your GPU. If a null value is passed, nvibrant will default to 100% (even if a device is connected at that port).

If you have multiple GPUs, you can pass a list of lists in order of device.

**Type:** `list of (null or percentage between 0% and 200% (both inclusive) or list of (null or percentage between 0% and 200% (both inclusive)))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "0%"    # HDMI
  null    # DP1
  "200%"  # DP2
]
```

**Declared in:** [home-manager/modules/services/nvibrant.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/nvibrant.nix)

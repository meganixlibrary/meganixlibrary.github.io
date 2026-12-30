---
title: "services.devilspie2"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/devilspie2.html"
license: "MIT"
options: 3
---

# services.devilspie2

## `services.devilspie2.enable`

Whether to enable Devilspie2, a window matching utility, allowing the user to perform scripted actions on windows as they are created.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/devilspie2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/devilspie2.nix)

## `services.devilspie2.package`

The devilspie2 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.devilspie2
```

**Declared in:** [home-manager/modules/services/devilspie2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/devilspie2.nix)

## `services.devilspie2.config`

Content of file placed in the devilspie2 config directory.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  if (get_window_class() == "Gnome-terminal") then
      make_always_on_top();
  end
''
```

**Declared in:** [home-manager/modules/services/devilspie2.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/devilspie2.nix)

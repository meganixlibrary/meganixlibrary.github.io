---
title: "dconf"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/dconf.html"
license: "MIT"
options: 2
---

# dconf

## `dconf.databases`

Settings to write to specific dconf user databases. See [`dconf.settings`](#dconfsettings) for details.

**Type:** `attribute set of attribute set of attribute set of (GVariant value)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/misc/dconf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/dconf.nix)

## `dconf.settings`

Settings to write to the dconf configuration system.

Note that the database is strongly-typed so you need to use the same types as described in the GSettings schema. For example, if an option is of type `uint32` (`u`), you need to wrap the number using the `lib.hm.gvariant.mkUint32` constructor. Otherwise, since Nix integers are implicitly coerced to `int32` (`i`), it would get stored in the database as such, and GSettings might be confused when loading the setting.

You might want to use [dconf2nix](https://github.com/gvolpe/dconf2nix) to convert dconf database dumps into compatible Nix expression.

**Type:** `attribute set of attribute set of (GVariant value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "org/gnome/calculator" = {
    button-mode = "programming";
    show-thousands = true;
    base = 10;
    word-size = 64;
    window-position = lib.hm.gvariant.mkTuple [100 100];
  };
}
```

**Declared in:** [home-manager/modules/misc/dconf.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/dconf.nix)

---
title: "services.xcape"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/xcape.html"
license: "MIT"
options: 4
---

# services.xcape

## `services.xcape.enable`

Whether to enable xcape.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xcape.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xcape.nix)

## `services.xcape.package`

The xcape package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xcape
```

**Declared in:** [home-manager/modules/services/xcape.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xcape.nix)

## `services.xcape.mapExpression`

The value has the grammar `Key[|OtherKey]`.

The list of key names is found in the header file `X11/keysymdef.h` (remove the `XK_` prefix). Note that due to limitations of X11 shifted keys must be specified as a shift key followed by the key to be pressed rather than the actual name of the character. For example to generate "{" the expression `Shift_L|bracketleft` could be used (assuming that you have a key with "{" above "\[").

You can also specify keys in decimal (prefix #), octal (#0), or hexadecimal (#0x). They will be interpreted as keycodes unless no corresponding key name is found.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Control_L = "Control_L|O";
  Shift_L = "Escape";
}
```

**Declared in:** [home-manager/modules/services/xcape.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xcape.nix)

## `services.xcape.timeout`

If you hold a key longer than this timeout, xcape will not generate a key event. Default is 500 ms.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
500
```

**Declared in:** [home-manager/modules/services/xcape.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xcape.nix)

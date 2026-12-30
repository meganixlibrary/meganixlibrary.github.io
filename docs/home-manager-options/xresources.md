---
title: "xresources"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/xresources.html"
license: "MIT"
options: 3
---

# xresources

## `xresources.extraConfig`

Additional X server resources contents. If this and all other xresources options are `null`, then this feature is disabled and no `~/.Xresources` link is produced.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
builtins.readFile (
    pkgs.fetchFromGitHub {
        owner = "solarized";
        repo = "xresources";
        rev = "025ceddbddf55f2eb4ab40b05889148aab9699fc";
        sha256 = "0lxv37gmh38y9d3l8nbnsm1mskcv10g3i83j0kac0a2qmypv1k9f";
    } + "/Xresources.dark"
)
```

**Declared in:** [home-manager/modules/xresources.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xresources.nix)

## `xresources.path`

Path where Home Manager should link the `.Xresources` file.

**Type:** `string`

**Default:**

```nix
"$HOME/.Xresources"
```

**Declared in:** [home-manager/modules/xresources.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xresources.nix)

## `xresources.properties`

X server resources that should be set. Booleans are formatted as "true" or "false" respectively. List elements are recursively formatted as a string and joined by commas. All other values are directly formatted using builtins.toString. Note, that 2-dimensional lists are not supported and specifying one will throw an exception. If this and all other xresources options are `null`, then this feature is disabled and no `~/.Xresources` link is produced.

**Type:** `null or (attribute set of (boolean or signed integer or floating point number or string or list of (boolean or signed integer or floating point number or string)))`

**Default:**

```nix
null
```

**Example:**

```nix
{
  "Emacs*toolBar" = 0;
  "XTerm*charClass" = [
    "37:48"
    "45-47:48"
    "58:48"
    "64:48"
    "126:48"
  ];
  "XTerm*faceName" = "dejavu sans mono";
}
```

**Declared in:** [home-manager/modules/xresources.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/xresources.nix)

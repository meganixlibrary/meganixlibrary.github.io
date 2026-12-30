---
title: "programs.onagre"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/onagre.html"
license: "MIT"
options: 3
---

# programs.onagre

## `programs.onagre.enable`

Whether to enable onagre.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/onagre.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onagre.nix)

## `programs.onagre.package`

The onagre package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.onagre
```

**Declared in:** [home-manager/modules/programs/onagre.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onagre.nix)

## `programs.onagre.style`

Configuration file to be written to theme.scss for setting Onagre's theme. The documentation can be found here: <https://github.com/onagre-launcher/onagre/wiki/Theming>

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  .onagre {
    --exit-unfocused: false;
    height: 250px;
    width: 400px;
    --font-family: "Iosevka,Iosevka Nerd Font";
    font-size: 18px;
    background: #151515;
    color: #414141;
    padding: 10px;
  
    .container {
      .rows {
        --height: fill-portion 6;
        .row-selected {
          color: #ffffff;
          --spacing: 3px;
        }
      }
  
      .scrollable {
        background: #151515;
        width: 0;
        .scroller {
          width: 0;
          color: #151515;
        }
      }
    }
  }
''
```

**Declared in:** [home-manager/modules/programs/onagre.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/onagre.nix)

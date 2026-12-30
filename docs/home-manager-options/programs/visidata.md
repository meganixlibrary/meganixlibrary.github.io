---
title: "programs.visidata"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/visidata.html"
license: "MIT"
options: 3
---

# programs.visidata

## `programs.visidata.enable`

Whether to enable Visidata.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/visidata.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/visidata.nix)

## `programs.visidata.package`

The visidata package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.visidata
```

**Declared in:** [home-manager/modules/programs/visidata.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/visidata.nix)

## `programs.visidata.visidatarc`

Configuration settings and Python function declarations to be written to ~/.visidatarc. All available options can be found here: <https://www.visidata.org/docs/>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  options.min_memory_mb=100  # stop processing without 100MB free
  
  bindkey('0', 'go-leftmost')   # alias '0' to go to first column, like vim
  
  def median(values):
      L = sorted(values)
      return L[len(L)//2]
  
  vd.aggregator('median', median)
''
```

**Declared in:** [home-manager/modules/programs/visidata.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/visidata.nix)

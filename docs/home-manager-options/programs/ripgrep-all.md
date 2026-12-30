---
title: "programs.ripgrep-all"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ripgrep-all.html"
license: "MIT"
options: 13
---

# programs.ripgrep-all

## `programs.ripgrep-all.enable`

Whether to enable ripgrep-all (rga).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.package`

The ripgrep-all package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.ripgrep-all
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters`

Custom adapters that invoke external preprocessing scripts. See \<link xlink:href="https://github.com/phiresky/ripgrep-all/wiki#custom-adapters"/>.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.args`

The output path hint; the placeholders are the same as for rga's `args`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.binary`

The path of the binary to run

**Type:** `absolute path`

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.description`

A description of this adapter; shown in rga's help

**Type:** `string`

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.disabled_by_default`

If true, the adapter will be disabled by default

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.extensions`

The file extensions this adapter supports

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "pdf"
]
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.match_only_by_mime`

if --rga-accurate, only match by mime types, ignore extensions completely

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.mimetypes`

If not null and --rga-accurate is enabled, mime type matching is used instead of file name matching

**Type:** `null or (list of string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "application/pdf"
]
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.name`

The unique identifier and name of this adapter; must only include a-z, 0-9, \_

**Type:** `string`

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.output_path_hint`

Setting this is useful if the output format is not plain text (.txt) but instead some other format that should be passed to another adapter

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"$\${input_virtual_path}.txt.asciipagebreaks"
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

## `programs.ripgrep-all.custom_adapters.*.version`

The version identifier used to key cache entries; change if the configuration or program changes

**Type:** `signed integer`

**Default:**

```nix
1
```

**Declared in:** [home-manager/modules/programs/ripgrep-all.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ripgrep-all.nix)

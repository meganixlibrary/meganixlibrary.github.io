---
title: "programs.pandoc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pandoc.html"
license: "MIT"
options: 7
---

# programs.pandoc

## `programs.pandoc.enable`

Whether to enable pandoc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pandoc.nix)

## `programs.pandoc.package`

The pandoc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pandoc
```

**Declared in:** [home-manager/modules/programs/pandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pandoc.nix)

## `programs.pandoc.citationStyles`

List of .csl files to install.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ path/to/file.csl ]
```

**Declared in:** [home-manager/modules/programs/pandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pandoc.nix)

## `programs.pandoc.defaults`

Options to set by default. These will be converted to JSON and written to a defaults file (see Default files in pandoc documentation).

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  citeproc = true;
  metadata = {
    author = "John Doe";
  };
  pdf-engine = "xelatex";
}
```

**Declared in:** [home-manager/modules/programs/pandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pandoc.nix)

## `programs.pandoc.defaultsFile`

Resulting defaults file.

**Type:** `absolute path` (read only)

**Declared in:** [home-manager/modules/programs/pandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pandoc.nix)

## `programs.pandoc.finalPackage`

Resulting package.

**Type:** `package` (read only)

**Declared in:** [home-manager/modules/programs/pandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pandoc.nix)

## `programs.pandoc.templates`

Custom templates.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "default.latex" = path/to/your/template;
}
```

**Declared in:** [home-manager/modules/programs/pandoc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pandoc.nix)

---
title: "programs.gnome-shell"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gnome-shell.html"
license: "MIT"
options: 7
---

# programs.gnome-shell

## `programs.gnome-shell.enable`

Whether to enable GNOME Shell customization.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gnome-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-shell.nix)

## `programs.gnome-shell.extensions`

List of GNOME Shell extensions.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  { package = pkgs.gnomeExtensions.dash-to-panel; }
  {
    id = "user-theme@gnome-shell-extensions.gcampax.github.com";
    package = pkgs.gnomeExtensions.user-themes;
  }
]
```

**Declared in:** [home-manager/modules/programs/gnome-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-shell.nix)

## `programs.gnome-shell.extensions.*.package`

Package providing a GNOME Shell extension in `$out/share/gnome-shell/extensions/${id}`.

**Type:** `package`

**Example:**

```nix
"pkgs.gnome-shell-extensions"
```

**Declared in:** [home-manager/modules/programs/gnome-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-shell.nix)

## `programs.gnome-shell.extensions.*.id`

ID of the GNOME Shell extension. If not provided, it will be obtained from `package.extensionUuid`.

**Type:** `string`

**Example:**

```nix
"user-theme@gnome-shell-extensions.gcampax.github.com"
```

**Declared in:** [home-manager/modules/programs/gnome-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-shell.nix)

## `programs.gnome-shell.theme`

Theme to use for GNOME Shell.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Example:**

```nix
{
  name = "Orchis";
  package = pkgs.orchis-theme;
}
```

**Declared in:** [home-manager/modules/programs/gnome-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-shell.nix)

## `programs.gnome-shell.theme.package`

Package providing a GNOME Shell theme in `$out/share/themes/${name}/gnome-shell`.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.orchis-theme
```

**Declared in:** [home-manager/modules/programs/gnome-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-shell.nix)

## `programs.gnome-shell.theme.name`

Name of the GNOME Shell theme.

**Type:** `string`

**Example:**

```nix
"Plata-Noir"
```

**Declared in:** [home-manager/modules/programs/gnome-shell.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-shell.nix)

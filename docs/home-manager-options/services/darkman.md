---
title: "services.darkman"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/darkman.html"
license: "MIT"
options: 6
---

# services.darkman

## `services.darkman.enable`

Whether to enable darkman, a tool that automatically switches dark-mode on and off based on the time of the day.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/darkman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/darkman.nix)

## `services.darkman.package`

The darkman package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.darkman
```

**Declared in:** [home-manager/modules/services/darkman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/darkman.nix)

## `services.darkman.darkModeScripts`

Scripts to run when switching to "dark mode".

Multiline strings are interpreted as Bash shell scripts and a shebang is not required.

**Type:** `attribute set of (absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gtk-theme = ''
    ${pkgs.dconf}/bin/dconf write \
        /org/gnome/desktop/interface/color-scheme "'prefer-dark'"
  '';
  my-python-script = pkgs.writers.writePython3 "my-python-script" { } ''
    print('Do something!')
  '';
}
```

**Declared in:** [home-manager/modules/services/darkman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/darkman.nix)

## `services.darkman.lightModeScripts`

Scripts to run when switching to "light mode".

Multiline strings are interpreted as Bash shell scripts and a shebang is not required.

**Type:** `attribute set of (absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gtk-theme = ''
    ${pkgs.dconf}/bin/dconf write \
        /org/gnome/desktop/interface/color-scheme "'prefer-light'"
  '';
  my-python-script = pkgs.writers.writePython3 "my-python-script" { } ''
    print('Do something!')
  '';
}
```

**Declared in:** [home-manager/modules/services/darkman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/darkman.nix)

## `services.darkman.scripts`

Scripts to run when switching modes, placed in `$XDG_DATA_HOME/darkman/`. Each script receives the new mode (`dark` or `light`) as its first argument, allowing a single script to handle both modes.

Multiline strings are interpreted as Bash shell scripts and a shebang is not required.

These scripts take precedence over legacy scripts of the same name in `darkModeScripts` and `lightModeScripts`.

**Type:** `attribute set of (absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  gtk-theme = ''
    if [ "$1" = "dark" ]; then
      ${pkgs.dconf}/bin/dconf write \
          /org/gnome/desktop/interface/color-scheme "'prefer-dark'"
    else
      ${pkgs.dconf}/bin/dconf write \
          /org/gnome/desktop/interface/color-scheme "'prefer-light'"
    fi
  '';
}
```

**Declared in:** [home-manager/modules/services/darkman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/darkman.nix)

## `services.darkman.settings`

Settings for the `darkman` command. See <https://darkman.whynothugo.nl/#CONFIGURATION> for details.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  lat = 52.3;
  lng = 4.8;
  usegeoclue = true;
}
```

**Declared in:** [home-manager/modules/services/darkman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/darkman.nix)

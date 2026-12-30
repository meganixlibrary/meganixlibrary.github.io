---
title: "services.espanso"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/espanso.html"
license: "MIT"
options: 7
---

# services.espanso

## `services.espanso.enable`

Whether to enable Espanso: cross platform text expander in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/espanso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/espanso.nix)

## `services.espanso.package`

The espanso package to use.

**Type:** `package`

**Default:**

```nix
pkgs.espanso
```

**Declared in:** [home-manager/modules/services/espanso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/espanso.nix)

## `services.espanso.package-wayland`

The espanso-wayland package to use. Which `espanso` package to use when running under wayland.

**Type:** `null or package`

**Default:**

```nix
pkgs.espanso-wayland
```

**Declared in:** [home-manager/modules/services/espanso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/espanso.nix)

## `services.espanso.configs`

The Espanso configuration to use. See <https://espanso.org/docs/configuration/basics/> for a description of available options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  default = { };
}
```

**Example:**

```nix
{
  default = {
    show_notifications = false;
  };
  vscode = {
    filter_title = "Visual Studio Code$";
    backend = "Clipboard";
  };
};
```

**Declared in:** [home-manager/modules/services/espanso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/espanso.nix)

## `services.espanso.matches`

The Espanso matches to use. See <https://espanso.org/docs/matches/basics/> for a description of available options.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  default = {
    matches = [ ];
  };
}
```

**Example:**

```nix
{
  base = {
    matches = [
      {
        trigger = ":now";
        replace = "It's {{currentdate}} {{currenttime}}";
      }
      {
        trigger = ":hello";
        replace = "line1\nline2";
      }
      {
        regex = ":hi(?P<person>.*)\\.";
        replace = "Hi {{person}}!";
      }
    ];
  };
  global_vars = {
    global_vars = [
      {
        name = "currentdate";
        type = "date";
        params = {format = "%d/%m/%Y";};
      }
      {
        name = "currenttime";
        type = "date";
        params = {format = "%R";};
      }
    ];
  };
};
```

**Declared in:** [home-manager/modules/services/espanso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/espanso.nix)

## `services.espanso.waylandSupport`

Whether to enable wayland support on linux

**Type:** `boolean`

**Default:**

```nix
"`true` on linux"
```

**Declared in:** [home-manager/modules/services/espanso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/espanso.nix)

## `services.espanso.x11Support`

Whether to enable x11 support on linux

**Type:** `boolean`

**Default:**

```nix
"`true` on linux"
```

**Declared in:** [home-manager/modules/services/espanso.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/espanso.nix)

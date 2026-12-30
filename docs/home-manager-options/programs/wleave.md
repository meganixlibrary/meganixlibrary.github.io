---
title: "programs.wleave"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/wleave.html"
license: "MIT"
options: 4
---

# programs.wleave

## `programs.wleave.enable`

Whether to enable wleave.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/wleave.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wleave.nix)

## `programs.wleave.package`

The wleave package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wleave
```

**Declared in:** [home-manager/modules/programs/wleave.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wleave.nix)

## `programs.wleave.settings`

Configuration for wleave. See <https://github.com/AMNatty/wleave#configuration> for supported values.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  margin = 200;
  buttons-per-row = "1/1";
  delay-command-ms = 100;
  close-on-lost-focus = true;
  show-keybinds = true;
  buttons = [
    {
      label = "lock";
      action = "swaylock";
      text = "Lock";
      keybind = "l";
      icon = "${pkgs.wleave}/share/wleave/icons/lock.svg";
    }
    {
      label = "logout";
      action = "loginctl terminate-user $USER";
      text = "Logout";
      keybind = "e";
      icon = "${pkgs.wleave}/share/wleave/icons/logout.svg";
    }
    {
      label = "shutdown";
      action = "systemctl poweroff";
      text = "Shutdown";
      keybind = "s";
      icon = "${pkgs.wleave}/share/wleave/icons/shutdown.svg";
    }
  ];
}
```

**Declared in:** [home-manager/modules/programs/wleave.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wleave.nix)

## `programs.wleave.style`

CSS style of wleave.

See <https://github.com/AMNatty/wleave#styling> for the documentation.

If the value is set to a path literal, then the path will be used as the css file.

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  window {
    background-color: rgba(12, 12, 12, 0.8);
  }
  
  button {
    color: var(--view-fg-color);
    background-color: var(--view-bg-color);
    border: none;
    padding: 10px;
  }
  
  button:hover,
  button:focus {
    color: var(--accent-color);
    background-color: var(--window-bg-color);
  }
''
```

**Declared in:** [home-manager/modules/programs/wleave.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wleave.nix)

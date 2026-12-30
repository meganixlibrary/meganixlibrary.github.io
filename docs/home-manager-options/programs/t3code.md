---
title: "programs.t3code"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/t3code.html"
license: "MIT"
options: 12
---

# programs.t3code

## `programs.t3code.enable`

Whether to enable T3 Code, a minimal web GUI for coding agents.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.package`

The t3code package to install.

The package puts `git`, `gh` and `codex` on t3code's `PATH` by default. Override it to enable other CLIs, such as Claude Code or OpenCode, for both the desktop app and the server.

**Type:** `null or package`

**Default:**

```nix
pkgs.t3code
```

**Example:**

```nix
pkgs.t3code.override {
  enableClaude = true;
  enableOpencode = true;
}
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.clientSettings`

Configuration written to t3code's `client-settings.json`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  favorites = [
    {
      model = "gpt-5.5";
      provider = "codex";
    }
  ];
  sidebarProjectGroupingMode = "repository";
  timestampFormat = "locale";
}
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.keybindings`

Configuration written to t3code's `keybindings.json`.

**Type:** `JSON value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    command = "terminal.toggle";
    key = "mod+j";
  }
  {
    command = "terminal.split";
    key = "mod+d";
    when = "terminalFocus";
  }
  {
    command = "diff.toggle";
    key = "mod+d";
    when = "!terminalFocus";
  }
]
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.mutableClientSettings`

Whether client settings (`client-settings.json`) can be updated by t3code.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.mutableKeybindings`

Whether user keybindings (`keybindings.json`) can be updated by t3code.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.mutableUserSettings`

Whether user settings (`settings.json`) can be updated by t3code.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.server.enable`

Whether to enable the t3code headless server as a user service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.server.environmentFile`

Path to an environment file (see [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html)) loaded by the service. The recommended way to pass secrets without exposing them in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/t3code"
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.server.extraArgs`

Extra arguments passed to `t3 serve`, for example `--host` and `--port`. Run `t3 serve --help` for the full list.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--host"
  "0.0.0.0"
  "--port"
  "3773"
]
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.themes`

Environment themes in `~/.t3/userdata/themes`, keyed by theme id.

Each value is a JSON attribute set or a path to a JSON file. Theme ids must contain 1 to 48 lowercase letters, digits or hyphens, start with a letter or digit, and must not conflict with T3's built-in themes.

T3 refuses symlinks, so Home Manager copies each theme into a regular file during activation. Unmanaged files are not removed.

To select a default, set `programs.t3code.userSettings.defaultTheme`.

**Type:** `attribute set of (absolute path or JSON value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  nightfall = {
    accent = "#7aa2f7";
    appearance = "dark";
    canvas = "#1a1b26";
    name = "Nightfall";
  };
}
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

## `programs.t3code.userSettings`

Configuration written to t3code's `settings.json`.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  enableProviderUpdateChecks = false;
  providerInstances = {
    codex = {
      config = {
        binaryPath = "codex";
        customModels = [ ];
        enabled = true;
        homePath = "";
        shadowHomePath = "";
      };
      driver = "codex";
      enabled = true;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/t3code.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/t3code.nix)

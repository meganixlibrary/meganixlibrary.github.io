---
title: "services.clipcat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/clipcat.html"
license: "MIT"
options: 7
---

# services.clipcat

## `services.clipcat.enable`

Whether to enable clipcat.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/clipcat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipcat.nix)

## `services.clipcat.enableSystemdUnit`

Enable clipcat's Systemd Unit.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/clipcat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipcat.nix)

## `services.clipcat.enableZshIntegration`

Whether to enable Zsh integration.

**Type:** `boolean`

**Default:**

[`home.shell.enableZshIntegration`](../home.md#homeshellenablezshintegration)

**Example:**

```nix
false
```

**Declared in:** [home-manager/modules/services/clipcat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipcat.nix)

## `services.clipcat.package`

The clipcat package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clipcat
```

**Declared in:** [home-manager/modules/services/clipcat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipcat.nix)

## `services.clipcat.ctlSettings`

Configuration settings for clipcatctl. All available options can be found here: <https://github.com/xrelkd/clipcat?tab=readme-ov-file#configuration>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    server_endpoint = "/run/user/<user-id>/clipcat/grpc.sock";
    log = {
      file_path = "/path/to/log/file";
      emit_journald = true;
      emit_stdout = false;
      emit_stderr = false;
      level = "INFO";
    };
  }
''
```

**Declared in:** [home-manager/modules/services/clipcat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipcat.nix)

## `services.clipcat.daemonSettings`

Configuration settings for clipcatd. All available options can be found here: <https://github.com/xrelkd/clipcat?tab=readme-ov-file#configuration>.

**Type:** `TOML value`

**Default:**

```nix
{
  daemonize = true;
}
```

**Example:**

```nix
''
  {
    daemonize = true;
    max_history = 50;
    history_file_path = "/home/<username>/.cache/clipcat/clipcatd-history";
    pid_file = "/run/user/<user-id>/clipcatd.pid";
    primary_threshold_ms = 5000;
    log = {
      file_path = "/path/to/log/file";
      emit_journald = true;
      emit_stdout = false;
      emit_stderr = false;
      level = "INFO";
    };
  }
''
```

**Declared in:** [home-manager/modules/services/clipcat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipcat.nix)

## `services.clipcat.menuSettings`

Configuration settings for clipcat-menu. All available options can be found here: <https://github.com/xrelkd/clipcat?tab=readme-ov-file#configuration>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  {
    server_endpoint = "/run/user/<user-id>/clipcat/grpc.sock";
    finder = "rofi";
    rofi = {
      line_length = 100;
      menu_length = 30;
      menu_prompt = "Clipcat";
      extra_arguments = [
        "-mesg"
        "Please select a clip"
      ];
    };
    dmenu = {
      line_length = 100;
      menu_length = 30;
      menu_prompt = "Clipcat";
    };
  }
''
```

**Declared in:** [home-manager/modules/services/clipcat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipcat.nix)

---
title: "services.emacs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/emacs.html"
license: "MIT"
options: 8
---

# services.emacs

## `services.emacs.enable`

Whether to enable the Emacs daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

## `services.emacs.package`

The Emacs package to use.

**Type:** `package`

**Default:**

```nix
if config.programs.emacs.enable then config.programs.emacs.finalPackage
else pkgs.emacs
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

## `services.emacs.client.enable`

Whether to enable generation of Emacs client desktop file.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

## `services.emacs.client.arguments`

Command-line arguments to pass to `emacsclient`.

**Type:** `list of string`

**Default:**

```nix
[
  "-c"
]
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

## `services.emacs.defaultEditor`

Whether to configure `emacsclient` as the default editor using the `EDITOR` and `VISUAL` environment variables.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

## `services.emacs.extraOptions`

Extra command-line arguments to pass to `emacs`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-f"
  "exwm-enable"
]
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

## `services.emacs.socketActivation.enable`

Whether to enable systemd socket activation for the Emacs service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

## `services.emacs.startWithUserSession`

Whether to launch Emacs service with the systemd user session. If it is `true`, Emacs service is started by `default.target`. If it is `"graphical"`, Emacs service is started by `graphical-session.target`.

**Type:** `boolean or value "graphical" (singular enum)`

**Default:**

```nix
!config.services.emacs.socketActivation.enable
```

**Example:**

```nix
"graphical"
```

**Declared in:** [home-manager/modules/services/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/emacs.nix)

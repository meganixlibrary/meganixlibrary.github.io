---
title: "home-manager"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/nixos/home-manager.html"
license: "MIT"
options: 12
---

# home-manager

Options of Home Manager's NixOS module, which are set in the NixOS configuration.

## `home-manager.enableLegacyProfileManagement`

Whether to enable legacy profile management during activation. When enabled, the Home Manager activation will produce a per-user `home-manager` Nix profile, just like in the standalone installation of Home Manager. Typically, this is not desired when Home Manager is embedded in the system configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.backupCommand`

On activation run this command on each existing file rather than exiting with an error.

**Type:** `null or string or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
${pkgs.trash-cli}/bin/trash
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.backupFileExtension`

On activation move existing files by appending the given file extension rather than exiting with an error.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"backup"
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.extraSpecialArgs`

Extra `specialArgs` passed to Home Manager. This option can be used to pass additional arguments to all modules.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ inherit emacs-overlay; }
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.minimal`

Whether to enable only the necessary modules that allow home-manager to function.

This can be used to allow vendoring a minimal list of modules yourself, rather than importing every single module.

THIS IS FOR ADVANCED USERS, AND WILL DISABLE ALMOST EVERY MODULE. THIS SHOULD NOT BE ENABLED UNLESS YOU KNOW THE IMPLICATIONS. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.overwriteBackup`

Whether to enable forced overwriting of existing backup files when using `backupFileExtension` .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.sharedModules`

Extra modules added to all users.

**Type:** `list of raw value`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ { home.packages = [ nixpkgs-fmt ]; } ]
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.startAsUserService`

Whether to activate each user's environment on demand, when they log in, using a systemd user service. If this option is off, all configured users' environments are instead activated during boot-up.

This option needs to be turned on in any situation where users' home directories are not available until they log in; for example, when using pam_mount.

Other usage scenarios are still experimental. It may speed up boot when there are many users; this has not yet been confirmed. It could break configurations where the configured users do not (or do not always) run their processes within a complete systemd-managed user context.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/nixos](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos)

## `home-manager.useGlobalPkgs`

Whether to enable using the system configuration's `pkgs` argument in Home Manager. This disables the Home Manager options `nixpkgs.*`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.useUserPackages`

Whether to enable installation of user packages through the `users.users.<name>.packages` option.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.users`

Per-user Home Manager configuration.

**Type:** `attribute set of (Home Manager module)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

## `home-manager.verbose`

Whether to enable verbose output on activation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/nixos/common.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/nixos/common.nix)

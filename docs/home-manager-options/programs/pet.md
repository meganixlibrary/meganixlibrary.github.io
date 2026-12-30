---
title: "programs.pet"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/pet.html"
license: "MIT"
options: 10
---

# programs.pet

## `programs.pet.enable`

Whether to enable pet.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.package`

The pet package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.pet
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.mutableSnippets`

Whether to load declarative snippets from a separate read-only directory, leaving the configured `snippetfile` setting writable for new snippets. The writable file is created if absent. Existing snippet directories are retained. Requires Pet's `snippetdirs` support. `pet edit` can still select a declarative snippet, which cannot be saved; edit declarative snippets through Home Manager instead.

When disabling this option, a writable file at the default snippet path follows Home Manager's usual collision and backup handling. Move it aside or configure backups before switching back when its contents differ from the declared snippets.

The configuration file itself remains read-only. `PET_CONFIG_DIR` is set to the Home Manager configuration directory.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.selectcmdPackage`

The fzf package to use. The package needed for the `settings.selectcmd`.

**Type:** `null or package`

**Default:**

```nix
pkgs.fzf
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.settings`

Settings written to `config.toml`. See the pet documentation for details.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.snippets`

The snippets.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.snippets.*.command`

The command.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"git rev-list --count HEAD"
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.snippets.*.description`

Description of the snippet.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Count the number of commits in the current branch"
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.snippets.*.output`

Example output of the command.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"473"
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

## `programs.pet.snippets.*.tag`

List of tags attached to the command.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "git"
  "nixpkgs"
]
```

**Declared in:** [home-manager/modules/programs/pet.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/pet.nix)

---
title: "programs.emacs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/emacs.html"
license: "MIT"
options: 5
---

# programs.emacs

## `programs.emacs.enable`

Whether to enable Emacs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/emacs.nix)

## `programs.emacs.package`

The emacs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.emacs
```

**Example:**

```nix
pkgs.emacs-nox
```

**Declared in:** [home-manager/modules/programs/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/emacs.nix)

## `programs.emacs.extraConfig`

Configuration to include in the Emacs default init file. See <https://www.gnu.org/software/emacs/manual/html_node/elisp/Init-File.html> for more.

Note, the `inhibit-startup-message` Emacs option cannot be set here since Emacs disallows setting it from the default initialization file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  (setq standard-indent 2)
''
```

**Declared in:** [home-manager/modules/programs/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/emacs.nix)

## `programs.emacs.extraPackages`

Extra packages available to Emacs. To get a list of available packages run: `nix-env -f '<nixpkgs>' -qaP -A emacsPackages`.

**Type:** `Function that takes an attribute set and returns a list containing a selection of the values of the input set`

**Default:**

```nix
"epkgs: []"
```

**Example:**

```nix
epkgs: [ epkgs.emms epkgs.magit ]
```

**Declared in:** [home-manager/modules/programs/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/emacs.nix)

## `programs.emacs.overrides`

Allows overriding packages within the Emacs package set.

**Type:** `An overlay function, takes self and super and returns an attribute set overriding the desired attributes.`

**Default:**

```nix
"self: super: {}"
```

**Example:**

```nix
self: super: rec {
  haskell-mode = self.melpaPackages.haskell-mode;
  # ...
};
```

**Declared in:** [home-manager/modules/programs/emacs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/emacs.nix)

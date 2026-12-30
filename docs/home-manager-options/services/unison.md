---
title: "services.unison"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/unison.html"
license: "MIT"
options: 6
---

# services.unison

## `services.unison.enable`

Whether to enable Unison synchronisation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/unison.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unison.nix)

## `services.unison.package`

The unison package to use.

**Type:** `package`

**Default:**

```nix
pkgs.unison
```

**Example:**

```nix
pkgs.unison.override { enableX11 = false; }
```

**Declared in:** [home-manager/modules/services/unison.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unison.nix)

## `services.unison.pairs`

Unison root pairs to keep synchronised.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "my-documents" = {
    roots = [
      "/home/user/documents"
      "ssh://remote/documents"
    ];
  };
}
```

**Declared in:** [home-manager/modules/services/unison.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unison.nix)

## `services.unison.pairs.<name>.commandOptions`

Additional command line options as a dictionary to pass to the `unison` program.

Use a list of strings to declare the same option multiple times.

See `unison(1)` for a list of available options.

**Type:** `attribute set of (string or list of string)`

**Default:**

```nix
{
  repeat = "watch";
  sshcmd = "${pkgs.openssh}/bin/ssh";
  ui = "text";
  auto = "true";
  batch = "true";
  log = "false"; # don't log to file, handled by systemd
}
```

**Declared in:** [home-manager/modules/services/unison.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unison.nix)

## `services.unison.pairs.<name>.roots`

Pair of roots to synchronise.

**Type:** `list of string of length 2`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/home/user/documents"
  "ssh://remote/documents"
]
```

**Declared in:** [home-manager/modules/services/unison.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unison.nix)

## `services.unison.pairs.<name>.stateDirectory`

Unison state directory to use.

**Type:** `absolute path`

**Default:**

```nix
"$XDG_DATA_HOME/unison"
```

**Declared in:** [home-manager/modules/services/unison.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/unison.nix)

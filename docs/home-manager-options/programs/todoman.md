---
title: "programs.todoman"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/todoman.html"
license: "MIT"
options: 4
---

# programs.todoman

## `programs.todoman.enable`

Whether to enable todoman.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/todoman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/todoman.nix)

## `programs.todoman.package`

The todoman package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.todoman
```

**Declared in:** [home-manager/modules/programs/todoman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/todoman.nix)

## `programs.todoman.extraConfig`

Text for configuration of todoman. The syntax is Python.

See [docs](`https://todoman.readthedocs.io/en/stable/man.html#id5`). for the full list of options.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  date_format = "%Y-%m-%d";
  time_format = "%H:%M";
  default_list = "Personal";
  default_due = 48;
''
```

**Declared in:** [home-manager/modules/programs/todoman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/todoman.nix)

## `programs.todoman.glob`

The glob expansion which matches all directories relevant.

**Type:** `string`

**Default:**

```nix
"*"
```

**Example:**

```nix
"*/*"
```

**Declared in:** [home-manager/modules/programs/todoman.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/todoman.nix)

---
title: "programs.gh"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gh.html"
license: "MIT"
options: 7
---

# programs.gh

## `programs.gh.enable`

Whether to enable GitHub CLI tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh.nix)

## `programs.gh.package`

The gh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gh
```

**Declared in:** [home-manager/modules/programs/gh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh.nix)

## `programs.gh.extensions`

gh extensions, see <https://cli.github.com/manual/gh_extension>.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.gh-eco ]
```

**Declared in:** [home-manager/modules/programs/gh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh.nix)

## `programs.gh.gitCredentialHelper.enable`

Whether to enable the gh git credential helper.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh.nix)

## `programs.gh.gitCredentialHelper.hosts`

GitHub hosts to enable the gh git credential helper for

**Type:** `list of string`

**Default:**

```nix
[
  "https://github.com"
  "https://gist.github.com"
]
```

**Example:**

```nix
[ "https://github.com" "https://github.example.com" ]
```

**Declared in:** [home-manager/modules/programs/gh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh.nix)

## `programs.gh.hosts`

Host-specific configuration written to `$XDG_CONFIG_HOME/gh/hosts.yml`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "github.com" = {
    user = "<your_username>";
  };
}
```

**Declared in:** [home-manager/modules/programs/gh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh.nix)

## `programs.gh.settings`

Configuration written to `$XDG_CONFIG_HOME/gh/config.yml`.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  git_protocol = "ssh";

  prompt = "enabled";

  aliases = {
    co = "pr checkout";
    pv = "pr view";
  };
};
```

**Declared in:** [home-manager/modules/programs/gh.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gh.nix)

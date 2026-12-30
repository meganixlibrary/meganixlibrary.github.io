---
title: "programs.go"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/go.html"
license: "MIT"
options: 9
---

# programs.go

## `programs.go.enable`

Whether to enable Go.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.package`

The go package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.go
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.packages`

Packages to add to GOPATH.

**Type:** `attribute set of absolute path`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "golang.org/x/text" = builtins.fetchGit "https://go.googlesource.com/text";
  "golang.org/x/time" = builtins.fetchGit "https://go.googlesource.com/time";
}
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.env`

Environment variables for Go. All the available options can be found running 'go env'.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  GOPATH = [
    "${config.home.homeDirectory}/mygo"
    "/another/go"
    "/yet/another/go"
  ];

  GOPRIVATE = [
    "*.corp.example.com"
    "rsc.io/private"
  ];

  CXX = "g++";
  GCCGO = "gccgo";
  GOAMD64 = "v1";
  GOARCH = "amd64";
  GOAUTH = "netrc";
};
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.env.GOPATH`

List of directories that should be used by the Go tooling.

**Type:** `string or list of string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.env.GOPRIVATE`

Controls which modules the 'go' command considers to be private (not available publicly) and should therefore not use the proxy or checksum database.

**Type:** `string or list of string`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.telemetry`

Options to configure Go telemetry mode.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.telemetry.date`

The date indicating the date at which the modefile was updated, in YYYY-MM-DD format. It's used to reset the timeout before the next telemetry report is uploaded when telemetry mode is set to "on".

**Type:** `string`

**Default:**

```nix
"1970-01-01"
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

## `programs.go.telemetry.mode`

Go telemetry mode to be set.

**Type:** `null or one of "off", "local", "on"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/go.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/go.nix)

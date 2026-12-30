---
title: "services.radicle"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/radicle.html"
license: "MIT"
options: 6
---

# services.radicle

## `services.radicle.node.enable`

Whether to enable Radicle Node.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/radicle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/radicle.nix)

## `services.radicle.node.package`

The radicle-node package to use.

**Type:** `package`

**Default:**

```nix
pkgs.radicle-node
```

**Declared in:** [home-manager/modules/services/radicle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/radicle.nix)

## `services.radicle.node.args`

Additional command line arguments to pass when executing `radicle-node`.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"--force"
```

**Declared in:** [home-manager/modules/services/radicle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/radicle.nix)

## `services.radicle.node.environment`

Environment to set when executing `radicle-node`.

**Type:** `attribute set of (null or string or absolute path or package)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RUST_BACKTRACE = "full";
}
```

**Declared in:** [home-manager/modules/services/radicle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/radicle.nix)

## `services.radicle.node.lazy.enable`

Whether to enable a proxy service to lazily start and stop Radicle Node on demand.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/radicle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/radicle.nix)

## `services.radicle.node.lazy.exitIdleTime`

The idle time after which no interaction with Radicle Node via the `rad` CLI should be stopped, in a format that `systemd-socket-proxyd(8)` understands for its `--exit-idle-time` argument.

**Type:** `string`

**Default:**

```nix
"30min"
```

**Example:**

```nix
"1h"
```

**Declared in:** [home-manager/modules/services/radicle.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/radicle.nix)

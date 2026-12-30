---
title: "services.cachix-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/cachix-agent.html"
license: "MIT"
options: 7
---

# services.cachix-agent

## `services.cachix-agent.enable`

Whether to enable Cachix Deploy Agent: <https://docs.cachix.org/deploy/>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/cachix-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cachix-agent.nix)

## `services.cachix-agent.package`

The cachix package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cachix
```

**Declared in:** [home-manager/modules/services/cachix-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cachix-agent.nix)

## `services.cachix-agent.credentialsFile`

Required file that needs to contain `CACHIX_AGENT_TOKEN=...`.

**Type:** `absolute path`

**Default:**

```nix
"${config.xdg.configHome}/cachix-agent.token"
```

**Declared in:** [home-manager/modules/services/cachix-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cachix-agent.nix)

## `services.cachix-agent.host`

Cachix URI to use.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/cachix-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cachix-agent.nix)

## `services.cachix-agent.name`

The unique agent name.

**Type:** `string`

**Declared in:** [home-manager/modules/services/cachix-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cachix-agent.nix)

## `services.cachix-agent.profile`

The Nix profile name.

**Type:** `string`

**Default:**

```nix
"home-manager"
```

**Declared in:** [home-manager/modules/services/cachix-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cachix-agent.nix)

## `services.cachix-agent.verbose`

Whether to enable verbose output.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/cachix-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/cachix-agent.nix)

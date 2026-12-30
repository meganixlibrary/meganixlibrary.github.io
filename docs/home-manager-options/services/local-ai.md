---
title: "services.local-ai"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/local-ai.html"
license: "MIT"
options: 3
---

# services.local-ai

## `services.local-ai.enable`

Whether to enable LocalAI is the free, Open Source OpenAI alternative..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/local-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/local-ai.nix)

## `services.local-ai.package`

The local-ai package to use.

**Type:** `package`

**Default:**

```nix
pkgs.local-ai
```

**Declared in:** [home-manager/modules/services/local-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/local-ai.nix)

## `services.local-ai.environment`

Additional environment variables for the local-ai service.

These variables are written to the world-readable Nix store as `Environment=` lines in the systemd unit, so avoid putting secrets such as `LOCALAI_API_KEY` here. You can set `systemd.user.services.local-ai.Service.EnvironmentFile` to a file outside the store instead.

See <https://localai.io/docs/reference/cli-reference/> for available options.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/services/local-ai.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/local-ai.nix)

---
title: "services.yubikey-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/yubikey-agent.html"
license: "MIT"
options: 2
---

# services.yubikey-agent

## `services.yubikey-agent.enable`

Whether to enable Seamless ssh-agent for YubiKeys.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/yubikey-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/yubikey-agent.nix)

## `services.yubikey-agent.package`

The yubikey-agent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yubikey-agent
```

**Declared in:** [home-manager/modules/services/yubikey-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/yubikey-agent.nix)

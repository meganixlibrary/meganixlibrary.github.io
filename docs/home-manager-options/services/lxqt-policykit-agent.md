---
title: "services.lxqt-policykit-agent"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/lxqt-policykit-agent.html"
license: "MIT"
options: 2
---

# services.lxqt-policykit-agent

## `services.lxqt-policykit-agent.enable`

Whether to enable LXQT Policykit Agent.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/lxqt-policykit-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/lxqt-policykit-agent.nix)

## `services.lxqt-policykit-agent.package`

The lxqt-policykit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lxqt.lxqt-policykit
```

**Declared in:** [home-manager/modules/services/lxqt-policykit-agent.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/lxqt-policykit-agent.nix)

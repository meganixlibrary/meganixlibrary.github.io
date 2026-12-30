---
title: "services.xembed-sni-proxy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/xembed-sni-proxy.html"
license: "MIT"
options: 2
---

# services.xembed-sni-proxy

## `services.xembed-sni-proxy.enable`

Whether to enable XEmbed SNI Proxy.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xembed-sni-proxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xembed-sni-proxy.nix)

## `services.xembed-sni-proxy.package`

The plasma-workspace package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.plasma-workspace
```

**Declared in:** [home-manager/modules/services/xembed-sni-proxy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xembed-sni-proxy.nix)

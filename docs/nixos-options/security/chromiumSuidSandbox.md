---
title: "security.chromiumSuidSandbox"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.chromiumSuidSandbox"
license: "MIT"
options: 1
---

# security.chromiumSuidSandbox

## `security.chromiumSuidSandbox.enable`

Whether to install the Chromium SUID sandbox which is an executable that Chromium may use in order to achieve sandboxing.

If you get the error "The SUID sandbox helper binary was found, but is not configured correctly.", turning this on might help.

Also, if the URL chrome://sandbox tells you that "You are not adequately sandboxed!", turning this on might resolve the issue.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/security/chromium-suid-sandbox.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/chromium-suid-sandbox.nix)

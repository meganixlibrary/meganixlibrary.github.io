---
title: "xfce4-dev-tools"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#xfce4-dev-tools"
license: "MIT"
---

# `xfce4-dev-tools`

This setup hook adds an `xdtAutogenPhase` that runs `xdt-autogen` before configure.

Use this hook for Xfce packages that need `xdt-autogen` before configure. Add `xfce4-dev-tools` to `nativeBuildInputs` to enable the phase.

```nix
{
  nativeBuildInputs = [ xfce4-dev-tools ];
}
```

Disable this behavior by setting `dontUseXdtAutogenPhase` to `true`.

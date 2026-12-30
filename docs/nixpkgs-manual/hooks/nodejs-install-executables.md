---
title: "nodejsInstallExecutables"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#nodejs-install-executables"
license: "MIT"
---

# nodejsInstallExecutables

Hook for wrapping Node.js executables. Primarily created for a multi-language environment.

## Examples

[Example 98](npm-build-hook.md#examples)

## Variables controlling `nodejsInstallExecutables`

### `nodejsInstallExecutables` Exclusive Variables

#### `makeWrapperArgs`

Flags to pass to the call to [`makeWrapper`](../stdenv/stdenv/shell-functions-and-utilities.md#makewrapper-executable-wrapperfile-args). To avoid double-wrapping, this flag can also be accessed in Bash.

```nix
stdenv.mkDerivation (finalAttrs: {
  #...
  dontWrapGApps = true;

  postInstall = ''
    makeWrapperArgs+=("''${gappsWrapperArgs[@]}")
  '';
  #...
})
```

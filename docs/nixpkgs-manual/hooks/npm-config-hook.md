---
title: "npmHooks.npmConfigHook"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#npm-config-hook"
license: "MIT"
---

# npmHooks.npmConfigHook

Hook for configuring packages that use npm. Primarily made for a multi-language environment.

## Examples

[Example 98](npm-build-hook.md#examples)

## Variables controlling `npmConfigHook`

### `npmConfigHook` Exclusive Variables

#### `npmDeps`

Derivation that contains the npm package dependencies. Usually built with `fetchNpmDeps`. This attribute is required or the hook will abort the build.

#### `makeCacheWritable`

Whether to make the dependency cache writable prior to installing the dependencies. Don't set this unless npm tries to write to the cache directory.

#### `npmInstallFlags`

Flags to pass to the `npm ci` call for installing the dependencies to the build environment. Defaults to `--ignore-scripts`, which cannot be removed. This does not control anything with the `npmInstallHook`.

#### `npmRebuildFlags`

Flags to pass to the `npm rebuild` command after the dependencies are installed to the environment.

### Honored Variables

The following variables are honored by the `npmConfigHook`.

- [`npmWorkspace`](../languages-frameworks/javascript.md#arguments)
- [`npmFlags`](../languages-frameworks/javascript.md#arguments)
- `npmRoot`

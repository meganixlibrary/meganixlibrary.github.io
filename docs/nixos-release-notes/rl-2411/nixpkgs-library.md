---
title: "Release 24.11 (“Vicuña”, 2024.11/28): Nixpkgs Library"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-24.11-lib"
license: "MIT"
part_of: "rl-2411.md"
---

# Release 24.11 (“Vicuña”, 2024.11/28): Nixpkgs Library

## Breaking changes

- [`lib.escapeShellArg`](../../nixpkgs-lib/lib.strings.md#libstringsescapeshellarg) and [`lib.escapeShellArgs`](../../nixpkgs-lib/lib.strings.md#libstringsescapeshellargs): Arguments that don't need to be escaped won't be anymore, which is not breaking according to the functions documentation, but it can cause breakages if used for the non-intended use cases.
- [`lib.warn msg val`](../../nixpkgs-lib/lib.trivial.md#libtrivialwarn) (and its relatives [`lib.warnIf`](../../nixpkgs-lib/lib.trivial.md#libtrivialwarnif) and [`lib.warnIfNot`](../../nixpkgs-lib/lib.trivial.md#libtrivialwarnifnot)) now require `msg` to be a string to match the behavior of the new [`builtins.warn`](https://nix.dev/manual/nix/2.25/language/builtins.html?highlight=warn#builtins-warn).
- `lib.mdDoc`: Removed after deprecation in the previous release.

## Additions and Improvements

New and extended interfaces:

- [`lib.fromHexString`](../../nixpkgs-lib/lib.trivial.md#libtrivialfromhexstring): Convert a hexadecimal string to it's integer representation.
- `lib.network.ipv6.fromString`: Parse an IPv6 address.
- [`lib.getLicenseFromSpdxIdOr`](../../nixpkgs-lib/lib.meta.md#libmetagetlicensefromspdxidor): Get the corresponding attribute in `lib.licenses` from an SPDX ID or fall back to the given default value.
- [`lib.licensesSpdx`](../../nixpkgs-lib/lib.meta.md#libmetalicensesspdx): Mapping of SPDX ID to the attributes in `lib.licenses`.
- [`lib.getFirstOutput`](../../nixpkgs-lib/lib.attrsets.md#libattrsetsgetfirstoutput): Like `getOutput` but with a list of fallback output names.
- [`lib.getInclude`](../../nixpkgs-lib/lib.attrsets.md#libattrsetsgetinclude) and [`lib.getStatic`](../../nixpkgs-lib/lib.attrsets.md#libattrsetsgetstatic): Get a package’s `include`/`static` output.
- [`lib.trim`](../../nixpkgs-lib/lib.strings.md#libstringstrim) and [`lib.trimWith`](../../nixpkgs-lib/lib.strings.md#libstringstrimwith): Remove leading and trailing whitespace from a string.
- [`lib.meta.defaultPriority`](../../nixpkgs-lib/lib.meta.md#libmetadefaultpriority): The default priority of packages in Nix.
- [`lib.toExtension`](../../nixpkgs-lib/lib.fixedPoints.md#libfixedpointstoextension): Convert to an extending function (overlay).
- `lib.fetchers.normalizeHash`: Convert an attrset containing one of `hash`, `sha256` or `sha512` into one containing `outputHash{,Algo}` as accepted by `mkDerivation`.
- `lib.fetchers.withNormalizedHash`: Wraps a function which accepts `outputHash{,Algo}` into one which accepts `hash`, `sha256` or `sha512`.
- Various builtins are now reexported in a more standard way:
  - `lib.map` -> `lib.lists.map` -> `builtins.map`
  - `lib.intersectAttrs` -> `lib.attrsets.intersectAttrs` -> `builtins.intersectAttrs`
  - `lib.removeAttrs` -> `lib.attrsets.removeAttrs` -> `builtins.removeAttrs`
  - `lib.match` -> `lib.strings.match` -> `builtins.match`
  - `lib.split` -> `lib.strings.split` -> `builtins.split`
  - `lib.typeOf` -> `builtins.typeOf`
  - `lib.unsafeGetAttrPos` -> `builtins.unsafeGetAttrPos`
- [`lib.cli.toGNUCommandLine`](../../nixpkgs-lib/lib.cli.md#libclitognucommandline) now supports the `optionValueSeparator` argument attribute to control the key-value separator for arguments.

Documentation improvements:

- Much of the documentation has been migrated to the [standard doc-comment format](https://github.com/NixOS/rfcs/pull/145), including [`lib.derivations`](../../nixpkgs-lib/lib.derivations.md), [`lib.fixedPoints`](../../nixpkgs-lib/lib.fixedPoints.md), [`lib.gvariant`](../../nixpkgs-lib/lib.gvariant.md), [`lib.filesystem`](../../nixpkgs-lib/lib.filesystem.md), [`lib.strings`](../../nixpkgs-lib/lib.strings.md), [`lib.meta`](../../nixpkgs-lib/lib.meta.md).
- [`lib.generators` documentation](../../nixpkgs-lib/lib.generators.md) is now improved and rendered in the manual.
- [`lib.cli` documentation](../../nixpkgs-lib/lib.cli.md) is now improved and rendered in the manual.
- [`lib.composeExtensions`](../../nixpkgs-lib/lib.fixedPoints.md#libfixedpointscomposeextensions) and [`lib.composeManyExtensions`](../../nixpkgs-lib/lib.fixedPoints.md#libfixedpointscomposemanyextensions) documentation is now improved.
- [`lib.importTOML`](../../nixpkgs-lib/lib.trivial.md#libtrivialimporttoml) and [`lib.importJSON`](../../nixpkgs-lib/lib.trivial.md#libtrivialimportjson)'s documentation now have an example.

Module System:

- `lib.importApply`: New function, imports a Nix expression file much like the module system would, after passing an extra positional argument to the function in the file.
- Improve error message when accessing an option that isn't defined.
- `lib.types.anything`: Don't fail to merge when specifying the same list multiple times.
- Improve error when loading a flake as a module.

## Deprecations

- `lib.options.mkPackageOptionMD` is now obsolete; use the identical [`lib.options.mkPackageOption`](../../nixpkgs-lib/lib.options.md#liboptionsmkpackageoption) instead.
- `lib.misc.mapAttrsFlatten` is now formally deprecated and will be removed in future releases; use the identical [`lib.attrsets.mapAttrsToList`](../../nixpkgs-lib/lib.attrsets.md#libattrsetsmapattrstolist) instead.
- `lib.isInOldestRelease`: Renamed to [`oldestSupportedReleaseIsAtLeast`](../../nixpkgs-lib/lib.trivial.md#libtrivialoldestsupportedreleaseisatleast) and deprecated.

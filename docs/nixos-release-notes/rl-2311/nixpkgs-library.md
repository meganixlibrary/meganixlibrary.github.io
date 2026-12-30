---
title: "Release 23.11 (“Tapir”, 2023.11/29): Nixpkgs Library"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-23.11-nixpkgs-lib"
license: "MIT"
part_of: "rl-2311.md"
---

# Release 23.11 (“Tapir”, 2023.11/29): Nixpkgs Library

## Breaking Changes

- [`lib.lists.foldl'`](../../nixpkgs-lib/lib.lists.md#liblistsfoldl-1) now always evaluates the initial accumulator argument first. If you depend on the lazier behavior, consider using [`lib.lists.foldl`](../../nixpkgs-lib/lib.lists.md#liblistsfoldl) or [`builtins.foldl'`](https://nixos.org/manual/nix/stable/language/builtins.html#builtins-foldl') instead.
- [`lib.attrsets.foldlAttrs`](../../nixpkgs-lib/lib.attrsets.md#libattrsetsfoldlattrs) now always evaluates the initial accumulator argument first.
- Now that the internal NixOS transition to Markdown documentation is complete, `lib.options.literalDocBook` has been removed after deprecation in 22.11.
- `lib.types.string` is now fully deprecated and gives a warning when used.

## Additions and Improvements

- [`lib.fileset`](../../nixpkgs-lib/lib.fileset.md): A new sub-library to select local files to use for sources, designed to be easy and safe to use.

  This aims to be a replacement for `lib.sources`-based filtering. To learn more about it, see [the blog post](https://www.tweag.io/blog/2023-11-28-file-sets/) or [the tutorial](https://nix.dev/tutorials/file-sets).

- [`lib.gvariant`](../../nixpkgs-lib/lib.gvariant.md): A partial and basic implementation of GVariant formatted strings. See [GVariant Format Strings](https://docs.gtk.org/glib/gvariant-format-strings.html) for details.

  > **Warning:** This API is not considered fully stable and it might therefore change in backwards incompatible ways without prior notice.

- [`lib.asserts`](../../nixpkgs-lib/lib.asserts.md): New function: [`assertEachOneOf`](../../nixpkgs-lib/lib.asserts.md#libassertsasserteachoneof).

- [`lib.attrsets`](../../nixpkgs-lib/lib.attrsets.md): New function: [`attrsToList`](../../nixpkgs-lib/lib.attrsets.md#libattrsetsattrstolist).

- [`lib.customisation`](../../nixpkgs-lib/lib.customisation.md): New function: [`makeScopeWithSplicing'`](../../nixpkgs-lib/lib.customisation.md#libcustomisationmakescopewithsplicing-1).

- [`lib.fixedPoints`](../../nixpkgs-lib/lib.fixedPoints.md): Documentation improvements for [`lib.fixedPoints.fix`](../../nixpkgs-lib/lib.fixedPoints.md#libfixedpointsfix).

- `lib.generators`: New functions: [`mkDconfKeyValue`](../../nixpkgs-lib/lib.generators.md#libgeneratorsmkdconfkeyvalue), [`toDconfINI`](../../nixpkgs-lib/lib.generators.md#libgeneratorstodconfini).

  `lib.generators.toKeyValue` now supports the `indent` attribute in its first argument.

- [`lib.lists`](../../nixpkgs-lib/lib.lists.md): New functions: [`findFirstIndex`](../../nixpkgs-lib/lib.lists.md#liblistsfindfirstindex), [`hasPrefix`](../../nixpkgs-lib/lib.lists.md#liblistshasprefix), [`removePrefix`](../../nixpkgs-lib/lib.lists.md#liblistsremoveprefix), [`commonPrefix`](../../nixpkgs-lib/lib.lists.md#liblistscommonprefix), [`allUnique`](../../nixpkgs-lib/lib.lists.md#liblistsallunique).

  Documentation improvements for [`lib.lists.foldl'`](../../nixpkgs-lib/lib.lists.md#liblistsfoldl-1).

- [`lib.meta`](../../nixpkgs-lib/lib.meta.md): Documentation of functions now gets rendered

- [`lib.path`](../../nixpkgs-lib/lib.path.md): New functions: [`hasPrefix`](../../nixpkgs-lib/lib.path.md#libpathhasprefix), [`removePrefix`](../../nixpkgs-lib/lib.path.md#libpathremoveprefix), [`splitRoot`](../../nixpkgs-lib/lib.path.md#libpathsplitroot), [`subpath.components`](../../nixpkgs-lib/lib.path.md#libpathsubpathcomponents).

- [`lib.strings`](../../nixpkgs-lib/lib.strings.md): New functions: [`replicate`](../../nixpkgs-lib/lib.strings.md#libstringsreplicate), [`cmakeOptionType`](../../nixpkgs-lib/lib.strings.md#libstringscmakeoptiontype), [`cmakeBool`](../../nixpkgs-lib/lib.strings.md#libstringscmakebool), [`cmakeFeature`](../../nixpkgs-lib/lib.strings.md#libstringscmakefeature).

- [`lib.trivial`](../../nixpkgs-lib/lib.trivial.md): New function: [`mirrorFunctionArgs`](../../nixpkgs-lib/lib.trivial.md#libtrivialmirrorfunctionargs).

- `lib.systems`: New function: [`equals`](https://nixos.org/manual/nixpkgs/stable#function-library-lib.systems.equals).

- [`lib.options`](../../nixpkgs-lib/lib.options.md): Improved documentation for [`mkPackageOption`](../../nixpkgs-lib/lib.options.md#liboptionsmkpackageoption).

  [`mkPackageOption`](../../nixpkgs-lib/lib.options.md#liboptionsmkpackageoption). now also supports the `pkgsText` attribute.

Module system:

- Options in the `options` module argument now have the `declarationPositions` attribute containing the position where the option was declared:

  ```
  $ nix-repl -f '<nixpkgs/nixos>' [...]
  nix-repl> :p options.environment.systemPackages.declarationPositions
  [ {
    column = 7;
    file = "/nix/store/vm9zf9wvfd628cchj0hdij1g4hzjrcz9-source/nixos/modules/config/system-path.nix";
    line = 62;
  } ]
  ```

  Not to be confused with `definitionsWithLocations`, which is the same but for option *definitions*.

- Improved error message for option declarations missing `mkOption`

## Deprecations

- `lib.meta.getExe pkg` (also available as `lib.getExe`) now gives a warning if `pkg.meta.mainProgram` is not set, but it continues to default to the derivation name. Nixpkgs accepts PRs that set `meta.mainProgram` on packages where it makes sense. Use `lib.getExe' pkg "some-command"` to avoid the warning and/or select a different executable.

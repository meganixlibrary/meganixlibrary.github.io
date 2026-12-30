---
title: "Release 24.05 (“Uakari”, 2024.05/31): Nixpkgs Library"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-24.05-nixpkgs-lib"
license: "MIT"
part_of: "rl-2405.md"
---

# Release 24.05 (“Uakari”, 2024.05/31): Nixpkgs Library

## Additions and Improvements

New functions:

- [`lib.asserts.assertEachOneOf`](../../nixpkgs-lib/lib.asserts.md#libassertsasserteachoneof): Check that each value is one of the allowed ones.
- [`lib.attrsets.longestValidPathPrefix`](../../nixpkgs-lib/lib.attrsets.md#libattrsetslongestvalidpathprefix): The longest prefix of an attribute path that refers to an existing attribute in a nesting of attribute sets.
- [`lib.attrsets.mapCartesianProduct`](../../nixpkgs-lib/lib.attrsets.md#libattrsetsmapcartesianproduct): Apply a function to the cartesian product of attribute set value combinations.
- [`lib.trivial.xor`](../../nixpkgs-lib/lib.trivial.md#libtrivialxor): Boolean "exclusive or"
- [`lib.lists.ifilter0`](../../nixpkgs-lib/lib.lists.md#liblistsifilter0): Filter a list for elements that satisfy a predicate function. The predicate function is called with both the index and value for each element.
- [`lib.lists.sortOn`](../../nixpkgs-lib/lib.lists.md#liblistssorton): Sort a list based on the default comparison of a derived property.
- [`lib.path.hasStorePathPrefix`](../../nixpkgs-lib/lib.path.md#libpathhasstorepathprefix): Whether a [path](https://nixos.org/manual/nix/stable/language/values.html#type-path) has a [store path](https://nixos.org/manual/nix/stable/store/store-path.html#store-path) as a prefix.
- [`lib.filesystem.packagesFromDirectoryRecursive`](../../nixpkgs-lib/lib.filesystem.md#libfilesystempackagesfromdirectoryrecursive): Transform a directory tree containing package files suitable for `callPackage` into a matching nested attribute set of derivations.
- [`lib.fileset.toList`](../../nixpkgs-lib/lib.fileset.md#libfilesettolist): The list of file paths contained in a given file set.
- [`lib.fileset.maybeMissing`](../../nixpkgs-lib/lib.fileset.md#libfilesetmaybemissing): Create a file set from a path that may or may not exist.
- [`lib.derivations.optionalDrvAttr`](../../nixpkgs-lib/lib.derivations.md#libderivationsoptionaldrvattr): Conditionally set a derivation attribute.
- [`lib.strings.makeIncludePath`](../../nixpkgs-lib/lib.strings.md#libstringsmakeincludepath): Construct an include search path (such as `C_INCLUDE_PATH`) containing the header files for a set of packages or paths.

Improvements:

- [`lib.fixedPoints.extends`](../../nixpkgs-lib/lib.fixedPoints.md#libfixedpointsextends): Better documentation
- [`lib.customisation.makeScope`](../../nixpkgs-lib/lib.customisation.md#libcustomisationmakescope): Better documentation
- [`lib.derivations.lazyDerivation`](../../nixpkgs-lib/lib.derivations.md#libderivationslazyderivation): Now supports multiple outputs with an `outputs` argument
- [`lib.gvariant`](../../nixpkgs-lib/lib.gvariant.md): Better error message for integers and attribute set values
- [`lib.filesets.gitTracked`](../../nixpkgs-lib/lib.fileset.md#libfilesetgittracked): Now works within store paths

Misc:

- The [`lib/` directory](https://github.com/NixOS/nixpkgs/tree/release-24.05/lib) is a self-contained flake now, including a working [`lib.trivial.version`](../../nixpkgs-lib/lib.trivial.md#libtrivialversion) (but note that fetching a subtree by itself is not supported in Nix yet)
- [Various minor performance improvements](https://github.com/NixOS/nixpkgs/issues?q=author%3Aadisbladis+label%3A%226.topic%3A+lib%22+created%3A%3C2024-05-31+)

Module System:

- New types:
  - [`types.attrTag`](../../nixos-manual/development/option-types.md): A tagged union type
  - `types.nonEmptyListOf`: A non-empty list
- Improved types:
  - `types.uniq`/`unique` now check the wrapped type

## Deprecations

- [`lib.options.mdDoc`](https://nixos.org/manual/nixpkgs/unstable#function-library-lib.options.mdDoc) is obsolete and now emits a warning. The core ecosystem has completely migrated to markdown, so marking markdown as markdown is redundant.
- `lib.attrsets.zipWithNames` is now a deprecated alias of [`lib.attrsets.zipAttrsWithNames`](../../nixpkgs-lib/lib.attrsets.md#libattrsetszipattrswithnames)
- `lib.attrsets.cartesianProductOfSets` has been renamed to [`lib.attrsets.cartesianProduct`](../../nixpkgs-lib/lib.attrsets.md#libattrsetscartesianproduct)

## Internal

- `lib` now has [Readme for contributing](https://github.com/NixOS/nixpkgs/tree/master/lib#readme).
- Some function's documentation is now written using the [accepted doc comment syntax](https://github.com/NixOS/rfcs/pull/145).
- `odoo` has been updated from `16.0.20231024` to `17.0.20240507`.

---
title: "Release 2.18 (2023-09-20)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/release-notes/rl-2.18.html"
license: "LGPL-2.1-or-later"
nav: "Releases > Release 2.18 (2023-09-20)"
---

# Release 2.18 (2023-09-20)

- Two new builtin functions, [`builtins.parseFlakeRef`](../language/builtins/parseflakeref-flake-ref.md) and [`builtins.flakeRefToString`](../language/builtins/flakereftostring-attrs.md), have been added. These functions are useful for converting between flake references encoded as attribute sets and URLs.

- [`builtins.toJSON`](../language/builtins/parseflakeref-flake-ref.md) now prints [--show-trace](../command-ref/conf-file/available-settings/show-trace.md) items for the path in which it finds an evaluation error.

- Error messages regarding malformed input to [`nix derivation add`](../command-ref/new-cli/nix3-derivation-add.md) are now clearer and more detailed.

- The `discard-references` feature has been stabilized. This means that the [unsafeDiscardReferences](../language/advanced-attributes.md#unsafediscardreferences) attribute is no longer guarded by an experimental flag and can be used freely.

- The JSON output for derived paths which are store paths is now a string, not an object with a single `path` field. This only affects `nix-build --json` when "building" non-derivation things like fetched sources, which is a no-op.

- A new builtin [`outputOf`](../language/builtins/outputof-derivation-reference-output-name.md) has been added. It is part of the [`dynamic-derivations`](../development/experimental-features.md#dynamic-derivations) experimental feature.

- Flake follow paths at depths greater than 2 are now handled correctly, preventing "follows a non-existent input" errors.

- [`nix-store --query`](../command-ref/nix-store/query.md) gained a new type of query: `--valid-derivers`. It returns all `.drv` files in the local store that *can be* used to build the output passed in argument. This is in contrast to `--deriver`, which returns the single `.drv` file that *was actually* used to build the output passed in argument. In case the output was substituted from a binary cache, this `.drv` file may only exist on said binary cache and not locally.

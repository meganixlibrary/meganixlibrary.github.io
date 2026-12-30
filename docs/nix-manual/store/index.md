---
title: "Nix Store"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/store/index.html"
license: "LGPL-2.1-or-later"
nav: "Nix Store"
---

# Nix Store

The *Nix store* is an abstraction to store immutable file system data (such as software packages) that can have dependencies on other such data.

Concretely, albeit using concepts that are only defined in the rest of the chapter, a store consists of:

- A set of [store objects](store-object.md), the immutable file system data.

  This can also be looked at as a map from [store paths](store-path.md) to store objects.

- A set of [derivations](derivation/index.md), instructions for building store objects.

  This can also be looked at as a map from [store paths](store-path.md) to derivations. Since store paths to derivations always end in `.drv`, and store paths to other store objects never do, the two maps can also be combined into one. Derivations can also be encoded as store objects too.

- A [build trace](build-trace.md), a record of which derivations have been built and what they produced.

  > **Warning:** The concept of a build trace is currently [**experimental**](../development/experimental-features.md#ca-derivations) and subject to change.

There are [multiple types of Nix stores](types/index.md) with different capabilities, such as the default one on the [local file system](types/local-store.md) (`/nix/store`) or [binary caches](types/http-binary-cache-store.md).

---
title: "Glossary"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/glossary.html"
license: "LGPL-2.1-or-later"
nav: "Glossary"
---

# Glossary

## `∅`

The empty set symbol. In the context of profile history, this denotes a package is not present in a particular version of the profile.

## `ε`

The epsilon symbol. In the context of a package, this means the version is empty. More precisely, the derivation does not have a version attribute.

## base directory

The location from which relative paths are resolved.

- For expressions in a file, the base directory is the directory containing that file. This is analogous to the directory of a [base URL](https://datatracker.ietf.org/doc/html/rfc1808#section-3.3).
- For expressions written in command line arguments with [`--expr`](command-ref/opt-common.md#--expr---e), the base directory is the current working directory.

## binary cache

A *binary cache* is a Nix store which uses a different format: its metadata and signatures are kept in `.narinfo` files rather than in a [Nix database](#nix-database). This different format simplifies serving store objects over the network, but cannot host builds. Examples of binary caches include S3 buckets and the [NixOS binary cache](https://cache.nixos.org).

## build system

Generic term for software that facilitates the building of software by automating the invocation of compilers, linkers, and other tools.

Nix can be used as a generic build system. It has no knowledge of any particular programming language or toolchain. These details are specified in [derivation expressions](#derivation-expression).

## closure

The closure of a store path is the set of store paths that are directly or indirectly “reachable” from that store path; that is, it’s the closure of the path under the *references* relation. For a package, the closure of its derivation is equivalent to the build-time dependencies, while the closure of its [output path](#output-path) is equivalent to its runtime dependencies. For correct deployment it is necessary to deploy whole closures, since otherwise at runtime files could be missing. The command `nix-store --query --requisites ` prints out closures of store paths.

As an example, if the [store object](#store-object) at path `P` contains a [reference](#reference) to a store object at path `Q`, then `Q` is in the closure of `P`. Further, if `Q` references `R` then `R` is also in the closure of `P`.

See [References](store/store-object.md#references) for details.

## content address

A [*content address*](https://en.wikipedia.org/wiki/Content-addressable_storage) is a secure way to reference immutable data. The reference is calculated directly from the content of the data being referenced, which means the reference is [*tamper proof*](https://en.wikipedia.org/wiki/Tamperproofing) --- variations of the data should always calculate to distinct content addresses.

For how Nix uses content addresses, see:

- [Content-Addressing File System Objects](store/file-system-object/content-address.md)
- [Content-Addressing Store Objects](store/store-object/content-address.md)
- [content-addressing derivation](#content-addressing-derivation)

Software Heritage's writing on [*Intrinsic and Extrinsic identifiers*](https://www.softwareheritage.org/2020/07/09/intrinsic-vs-extrinsic-identifiers) is also a good introduction to the value of content-addressing over other referencing schemes.

Besides content addressing, the Nix store also uses [input addressing](#input-addressed-store-object).

## content-addressed storage

The industry term for storage and retrieval systems using [content addressing](#content-address). A Nix store also has [input addressing](#input-addressed-store-object), and metadata.

## content-addressed store object

A [store object](#store-object) which is [content-addressed](#content-address), i.e. whose [store path](#store-path) is determined by its contents. This includes derivations, the outputs of [content-addressing derivations](#content-addressing-derivation), and the outputs of [fixed-output derivations](#fixed-output-derivation-fod).

See [Content-Addressing Store Objects](store/store-object/content-address.md) for details.

## content-addressing derivation

A derivation which has the [`__contentAddressed`](language/advanced-attributes.md#__contentaddressed) attribute set to `true`.

## derivation

A derivation can be thought of as a [pure function](https://en.wikipedia.org/wiki/Pure_function) that produces new [store objects](#store-object) from existing store objects.

Derivations are implemented as [operating system processes that run in a sandbox](store/building.md). This sandbox by default only allows reading from store objects specified as inputs, and only allows writing to designated [outputs](#output) to be [captured as store objects](store/building.md#processing-outputs).

A derivation is typically specified as a [derivation expression](#derivation-expression) in the [Nix language](language/index.md), and [instantiated](#instantiate-instantiation) to a [store derivation](#store-derivation). There are multiple ways of obtaining store objects from store derivations, collectively called [realisation](#realise-realisation).

## derivation expression

A description of a [store derivation](#store-derivation) using the [`derivation` primitive](language/derivations.md) in the [Nix language](language/index.md).

## derivation path

A [store path](#store-path) which uniquely identifies a [store derivation](#store-derivation).

See [Referencing Store Derivations](store/derivation/index.md#referencing-derivations) for details.

Not to be confused with \[deriving path\].

## deriver

The [store derivation](#store-derivation) that produced an [output path](#output-path).

The deriver for an output path can be queried with the `--deriver` option to [`nix-store --query`](command-ref/nix-store/query.md).

## deriving path

Deriving paths are a way to refer to [store objects](#store-object) that might not yet be [realised](#realise-realisation).

See [Deriving Path](store/derivation/index.md#deriving-path) for details.

Not to be confused with [derivation path](#derivation-path).

## directed acyclic graph

A [directed acyclic graph](https://en.wikipedia.org/wiki/Directed_acyclic_graph) (DAG) is graph whose edges are given a direction ("a to b" is not the same edge as "b to a"), and for which no possible path (created by joining together edges) forms a cycle.

DAGs are very important to Nix. In particular, the non-self-[references](#reference) of [store object](#store-object) form a cycle.

## experimental feature

Not yet stabilized functionality guarded by named experimental feature flags. These flags are enabled or disabled with the [`experimental-features`](command-ref/conf-file/available-settings/experimental-features.md) setting.

See the contribution guide on the [purpose and lifecycle of experimental feaures](development/experimental-features.md).

## file system object

The Nix data model for representing simplified file system data.

See [File System Object](store/file-system-object.md) for details.

## fixed-output derivation (FOD)

A [store derivation](#store-derivation) where a cryptographic hash of the [output](#output) is determined in advance using the [`outputHash`](language/advanced-attributes.md#outputhash) attribute, and where the [`builder`](language/derivations.md#builder-path--string) executable has access to the network.

## IFD

[Import From Derivation](language/import-from-derivation.md)

## impure derivation

[An experimental feature](development/experimental-features.md#impure-derivations) that allows derivations to be explicitly marked as impure, so that they are always rebuilt, and their outputs not reused by subsequent calls to realise them.

## input-addressed store object

A store object produced by building a non-[content-addressed](#content-addressing-derivation), non-[fixed-output](#fixed-output-derivation-fod) derivation.

See [input-addressing derivation outputs](store/derivation/outputs/input-address.md) for details.

## installable

Something that can be realised in the Nix store.

See [installables](command-ref/new-cli/nix.md#installables) for [`nix` commands](command-ref/new-cli/nix.md) (experimental) for details.

## instantiate, instantiation

Translate a [derivation expression](#derivation-expression) into a [store derivation](#store-derivation).

See [`nix-instantiate`](command-ref/nix-instantiate.md), which produces a store derivation from a Nix expression that evaluates to a derivation.

## Nix Archive (NAR)

A *N*ix *AR*chive. This is a serialisation of a path in the Nix store. It can contain regular files, directories and symbolic links. NARs are generated and unpacked using `nix-store --dump` and `nix-store --restore`.

See [Nix Archive](store/file-system-object/content-address.md#nix-archive-nar) for details.

## Nix database

An SQlite database to track [reference](#reference)s between [store object](#store-object)s. This is an implementation detail of the [local store](store/types/local-store.md).

Default location: `/nix/var/nix/db`.

## Nix expression

A syntactically valid use of the [Nix language](language/index.md).

> **Example**
>
> The contents of a `.nix` file form a Nix expression.

Nix expressions specify [derivation expressions](#derivation-expression), which are [instantiated](#instantiate-instantiation) into the Nix store as [store derivations](#store-derivation). These derivations can then be [realised](#realise-realisation) to produce [outputs](#output).

> **Example**
>
> Building and deploying software using Nix entails writing Nix expressions to describe [packages](#package) and compositions thereof.

## Nix instance

1.  An installation of Nix, which includes the presence of a [store](#store), and the Nix package manager which operates on that store. A local Nix installation and a [remote builder](advanced-topics/distributed-builds.md) are two examples of Nix instances.
2.  A running Nix process, such as the `nix` command.

## output

A [store object](#store-object) produced by a [store derivation](#store-derivation). See [the `outputs` argument to the `derivation` function](language/derivations.md#optional) for details.

## output closure

The [closure](#closure) of an [output path](#output-path). It only contains what is \[reachable\] from the output.

## output path

The [store path](#store-path) to the [output](#output) of a [store derivation](#store-derivation).

## package

A software package; files that belong together for a particular purpose, and metadata.

Nix represents files as [file system objects](#file-system-object), and how they belong together is encoded as [references](#reference) between [store objects](#store-object) that contain these file system objects.

The [Nix language](language/index.md) allows denoting packages in terms of [attribute sets](language/types.md#attribute-set) containing:

- attributes that refer to the files of a package, typically in the form of [derivation outputs](#output),
- attributes with metadata, such as information about how the package is supposed to be used.

The exact shape of these attribute sets is up to convention.

## profile

A symlink to the current *user environment* of a user, e.g., `/nix/var/nix/profiles/default`.

## purity

The assumption that equal Nix derivations when run always produce the same output. This cannot be guaranteed in general (e.g., a builder can rely on external inputs such as the network or the system time) but the Nix model assumes it.

## reachable

A store path `Q` is reachable from another store path `P` if `Q` is in the *closure* of the *references* relation.

See [References](store/store-object.md#references) for details.

## realise, realisation

Ensure a [store path](#store-path) is [valid](#validity).

This can be achieved by:

- Fetching a pre-built [store object](#store-object) from a [substituter](#substituter)
- [Building](store/building.md) the corresponding [store derivation](#store-derivation)
- Delegating to a [remote machine](command-ref/conf-file/available-settings/builders.md) and retrieving the outputs

See [`nix-store --realise`](command-ref/nix-store/realise.md) for a detailed description of the algorithm.

See also [`nix-build`](command-ref/nix-build.md) and [`nix build`](command-ref/new-cli/nix3-build.md) (experimental).

## reference

An edge from one [store object](#store-object) to another.

See [References](store/store-object.md#references) for details.

See [References](store/store-object.md#references) for details.

## referrer

A reversed edge from one [store object](#store-object) to another.

## requisite

A store object \[reachable\] by a path (chain of references) from a given [store object](#store-object). The [closure](#closure) is the set of requisites.

See [References](store/store-object.md#references) for details.

## store

A collection of [store objects](#store-object), with operations to manipulate that collection. See [Nix Store](store/index.md) for details.

There are many types of stores, see [Store Types](store/types/index.md) for details.

## store derivation

A [derivation](#derivation) represented as a [store object](#store-object).

See [Store Derivation](store/derivation/index.md#store-derivation) for details.

## store object

Part of the contents of a [store](#store).

A store object consists of a [file system object](#file-system-object), [references](#reference) to other store objects, and other metadata. It can be referred to by a [store path](#store-path).

See [Store Object](store/store-object.md) for details.

## store path

The location of a [store object](#store-object) in the file system, i.e., an immediate child of the Nix store directory.

> **Example**
>
> `/nix/store/jf6gn2dzna4nmsfbdxsd7kwhsk6gnnlr-git-2.38.1`

See [Store Path](store/store-path.md) for details.

## string interpolation

Expanding expressions enclosed in `${ }` within a [string](language/types.md#string), [path](language/types.md#path), or [attribute name](language/types.md#attribute-set).

See [String interpolation](language/string-interpolation.md) for details.

## SRI

[Subresource Integrity](https://www.w3.org/TR/SRI/) (SRI) is a [W3C specification](https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity) for integrity metadata. Nix uses the SRI hash format (`<algorithm>-<Base64 hash>`) to specify content hashes in a way that is self-describing, since the hash algorithm is part of the format.

## substitute

A substitute is a command invocation stored in the [Nix database](#nix-database) that describes how to build a store object, bypassing the normal build mechanism (i.e., derivations). Typically, the substitute builds the store object by downloading a pre-built version of the store object from some server.

## substituter

An additional store from which Nix can obtain store objects instead of building them. Often the substituter is a [binary cache](#binary-cache), but any store can serve as substituter.

See the [`substituters` configuration option](command-ref/conf-file/available-settings/substituters.md) for details.

## user environment

An automatically generated store object that consists of a set of symlinks to “active” applications, i.e., other store paths. These are generated automatically by [`nix-env`](command-ref/nix-env.md). See *profiles*.

## validity

A store path is valid if all [store object](#store-object)s in its [closure](#closure) can be read from the [store](#store).

For a [local store](store/types/local-store.md), this means:

- The store path leads to an existing [store object](#store-object) in that [store](#store).
- The store path is listed in the [Nix database](#nix-database) as being valid.
- All paths in the store path's [closure](#closure) are valid.

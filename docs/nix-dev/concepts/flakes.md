---
title: "Flakes"
source: "nix-dev"
url: "https://nix.dev/concepts/flakes.html"
license: "CC-BY-SA-4.0"
---

# Flakes

- **Author:** Kiara Grouwstra [@kiara](https://github.com/kiara)

## What are flakes?

Flakes offer an entrypoint file `flake.nix` aimed at sharing Nix code. They make it easy to build programs with the same version.

`flake.nix` is a file that declares inputs and outputs with a [standard structure](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake.html#flake-format).

> Note: [Experimental](https://nix.dev/manual/nix/stable/development/experimental-features#xp-feature-flakes), requires [Nix 2.4](https://nix.dev/manual/nix/stable/release-notes/rl-2.4.html#highlights).

This file can look like:

```nix
{
  description = "My example flake";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
  };

  outputs = { self, nixpkgs }: {
    packages.x86_64-linux = {
      default = self.packages.x86_64-linux.hello;
      hello = nixpkgs.legacyPackages.x86_64-linux.hello;
    };
  };
}
```

[`outputs`](https://wiki.nixos.org/wiki/Flakes#Output_schema) include various [built-in types](https://github.com/NixOS/nix/blob/38c755f168b7c38cd4687aacf5d7e59f049658d3/src/nix/flake.cc#L594-L769), but can be [extended](https://github.com/NixOS/nix/blob/38c755f168b7c38cd4687aacf5d7e59f049658d3/src/nix/flake.cc#L772-L776). You can find an overview of these on the [wiki](https://wiki.nixos.org/wiki/Flakes#Output_schema).

[`inputs`](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake.html#flake-inputs) let you declare dependencies.

Nix creates a [`flake.lock`](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake.html#lock-files) to pin dependencies once you run a [`nix` command](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix.html).

If these dependencies have `inputs` of their own, Nix will check *their* lock files to find the versions to use. Using the same versions helps make sure programs work as intended, but you can override these.

[`nix` command](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix.html)s natively integrate with flakes by default.

```bash
nix build github:NixOS/nixpkgs#hello
```

You may pass [references](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-flake#flake-references) to local (e.g. `.`) or remote (e.g. `github:NixOS/nixpkgs`) project directories. For further details see the reference on [`nix` command](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix.html)s.

Aliases to flakes are stored in a [registry](https://github.com/NixOS/flake-registry). This can be extended by [command-line](https://nix.dev/manual/nix/2.28/command-ref/new-cli/nix3-registry.html) or by [NixOS](../reference/glossary.md#nixos) option [`nix.registry`](https://search.nixos.org/options?channel=unstable&show=nix.registry&query=registry).

The NixOS manual further explains [flake-based installs](https://nixos.org/manual/nixos/stable/#sec-installation-manual-installing).

## Should I use flakes in my project?

Flakes are an experimental extension format with outstanding issues. Its functionality can generally be achieved without them as well.

If you need to run existing software that already used flakes, or want to contribute to their development, feel free to use them. If you want to write Nix code yourself, consider also our guide on [dependency management](https://nix.dev/guides/recipes/dependency-management.html).[^1] This overview can help get what you need from flakes while preserving compatibility.

### Discoverability

A first step in use of flakes is to add a `flake.nix` file specifying `outputs`.

Pros:

- Use the code from other flake projects.
- Nix checks `flake.nix`'s structure is valid.

Cons:

- Flakes have no [parameters](https://github.com/NixOS/nix/issues/2861). This means `flake.nix` and its end-user must be explicit about the used [`system`](https://github.com/NixOS/nix/issues/3843). This is made easier by say [`flake-utils`](https://github.com/numtide/flake-utils).
- As an experimental feature, flakes can still change.

Alternatives:

- Use flakes as thin wrappers over existing Nix code. This way, code can be used in both ways.
- Use Nix modules: flake users can import these with `flake = false;`.
- Since NixOS 26.05, one or more NixOS configurations can be loaded from a single [`system.nix` entrypoint](https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-26.05-highlights).

### Running commands

Flakes are used from Nix's [v3 `nix` command line interface](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix.html). It can build or run programs by a reference like `.` or `github:NixOS/nixpkgs`.

You can enable this for one command by adding:

```
 --experimental-features 'nix-command flakes'
```

Or permanently in NixOS or Home Manager configurations using:

```
nix.settings.experimental-features = [ "nix-command" "flakes" ];
```

To build the derivation in your `flake.nix`'s `packages.x86_64-linux.default`, run:

```bash
nix build .#packages.x86_64-linux.default
```

You can shorten this to `nix build .#default`, or just `nix build`.

`nix run` runs programs in `outputs.apps`. `nix run .#default` runs `outputs.apps.default`. Just `nix run` also runs that.

For example, to run the `hello` package from [Nixpkgs](../reference/glossary.md#nixpkgs):

```bash
nix run nixpkgs#hello -- --greeting "hello from flakes"
```

This uses the version set by your registry's alias `nixpkgs`.

To run the `hello` package from [Nixpkgs](../reference/glossary.md#nixpkgs)' `nixpkgs-unstable` branch:

```bash
nix run github:NixOS/nixpkgs/nixpkgs-unstable#hello
```

Pros:

- Flakes cache builds to save time on later identical builds. This can save time if you run unchanged builds in Continuous Integration, for example.
- Flakes promote making programs easy to run, also from remote repositories.
- Flakes default to running in [pure mode](https://nix.dev/manual/nix/stable/tutorials/nix-language.html#impurities). This promotes a style of writing programs more likely to make them reproducible[^2].
- Flakes build only tracked files, for projects using [Git](https://git-scm.com/). This helps prevent rebuilds.

Cons:

- Builds copy the whole flake directory to the Nix store. This caches them, but can be [slower](https://github.com/NixOS/nix/issues/3121) for large repositories like [Nixpkgs](../reference/glossary.md#nixpkgs).
- The implementation still has issues for both [flakes](https://github.com/NixOS/nix/issues?q=is%3Aissue+is%3Aopen+label%3Aflakes+sort%3Areactions-%2B1-desc) and the [v3 CLI](https://github.com/NixOS/nix/issues?q=is%3Aissue+is%3Aopen+label%3Anew-cli+sort%3Areactions-%2B1-desc).
- Files must be staged for flakes to see them.

Alternatives:

- Plain Nix files can be used with the \[v2 commands\] (like [`nix-build`](https://nix.dev/manual/nix/stable/command-ref/nix-build.html), [`nix-shell`](https://nix.dev/manual/nix/stable/command-ref/nix-shell.html)), or with v3 commands' [`--file` flag](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-build.html#options-that-change-the-interpretation-of-installables) or `-f`.
- In [NixOS](../reference/glossary.md#nixos), you can make v3 commands' `nixpkgs` to a package set `pkgs` by setting [`nixpkgs.flake.source = pkgs.path;`](https://search.nixos.org/options?channel=unstable&show=nixpkgs.flake.source&query=nixpkgs.flake.source) in your NixOS configuration. Also see [managing dependencies](https://nix.dev/guides/recipes/dependency-management#managing-nixos-configurations).
- Using [`builtins.fetchTree`](https://noogle.dev/f/builtins/fetchTree) from experimental feature [`fetch-tree`](https://nix.dev/manual/nix/stable/development/experimental-features#xp-feature-fetch-tree), [`nix run`](https://nix.dev/manual/nix/stable/command-ref/new-cli/nix3-run.html) may be emulated[^3] for non-flake entrypoints.

### Dependency management

Flakes' `inputs` attribute can manage dependencies. By default this handles recursive dependencies implicitly. In case a library is used multiple times, this can give different versions of the same library. You can override these if you want using `follows` statements:

```
{
  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
    home-manager = {
      url = "github:nix-community/home-manager";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };
}
```

This way, Home Manager's inputs reuse your chosen `nixpkgs`.

Pros:

- Make it easy to reproduce published software, following the versions they used.
- You can override recursive inputs.

Cons:

- Flakes by default follow versions from dependencies' `flake.lock`, so if you don't override these with `follows`, you may get:
  - multiple versions of the same dependency.
  - outdated dependencies, if their versions are not actively updated.
- Dependencies are fetched eagerly, loading dependencies you may not use.
- Dependencies managed by flake inputs are hard to override if you don't also use flakes.
- If your flake is used as a library, you need to add `follows` statements for all recursive inputs. Otherwise downstream consumers cannot add their `follows` on your indirect inputs.

Alternatives:

- Handle dependencies with [`npins`](https://nix.dev/guides/recipes/dependency-management.html).
- Handle dependencies inline using functions such as the [fetchers](https://nixos.org/manual/nixpkgs/stable/#chap-pkgs-fetchers) or [`builtins.fetchTree`](https://noogle.dev/f/builtins/fetchTree).
- Use `inputs.<name>.flake = false;`

### Flake-only Nix

As flakes (largely[^4]) use Nix as an internal language, you could even place all Nix code in flake files. In the community, such a coding style is called dendritic pattern. Using flakes, this pattern gets easier with library [`flake-parts`](https://github.com/hercules-ci/flake-parts), which lets you spread code over different flake-like files.

Pros:

- Helps use flakes' schema and inputs from any such Nix code.

Cons:

- Makes it harder to access this code without using flakes.

Alternatives:

- Use flakes as thin wrappers over existing Nix code, so code can be used in both ways.
- Use library [`flake-compat`](https://github.com/NixOS/flake-compat) to expose a flake's default package or shell to non-flake users.
- Propagate needed parameters across modules explicitly or with NixOS's [`specialArgs`](https://nixos.org/manual/nixos/unstable/options#opt-_module.args).

### History

- Conception
  - Flakes were proposed in [RFC 49](https://github.com/NixOS/rfcs/pull/49), and introduced in a [blog post](https://tweag.io/blog/2020-05-25-flakes/).
- Design
  - The flakes proposal was criticised for trying to solve too many problems at once and at the wrong abstraction layer.
  - The design still has [various problems](https://wiki.lix.systems/books/lix-contributors/page/flakes-feature-freeze#bkmrk-design-issues-of-fla) including around versioning, composability, cross-compilation, and tight coupling with nixpkgs.
  - There are also still many [open design questions](https://github.com/NixOS/nix/issues?q=is%3Aissue+is%3Aopen+label%3Anew-cli+sort%3Areactions-%2B1-desc) around the `nix` CLI.
- Implementation
  - There are still [problems with the implementation](https://github.com/NixOS/nix/issues?q=is%3Aissue+is%3Aopen+label%3Aflakes+sort%3Areactions-%2B1-desc).
- Process
  - While there were still outstanding concerns about the design, the implementation was merged without the RFC having been accepted (and in fact being withdrawn on merge), raising questions about proper process.
  - The RFC was closed with no timeline to conclude the experiment.
  - Flakes had become depended on by many projects, making it harder to iterate on their design without breaking many people's code.
- Community
  - The design had not been accepted by all parts of the community, with e.g. [Nixpkgs](../reference/glossary.md#nixpkgs) not using it in its internal tooling. As a result of this, branching approaches to flakes have been made, with e.g. company Determinate Systems (which offers proprietary features around flakes) unilaterally declaring the feature stable, while community-driven Nix fork Lix [consolidated the featureset](https://wiki.lix.systems/books/lix-contributors/page/flake-stabilisation-proposal) to a de-facto 'v1'. Such branching could potentially end up breaking the promise of a unified interface that propelled the flakes experiment in the first place.

## Further reading

- [wiki article](https://wiki.nixos.org/wiki/Flakes)
- [Flakes aren't real and cannot hurt you: a guide to using Nix flakes the non-flake way](https://jade.fyi/blog/flakes-arent-real/) (Jade Lovelace, January 2024)
- [Nix Flakes is an experiment that did too much at once...](https://samuel.dionne-riel.com/blog/2023/09/06/flakes-is-an-experiment-that-did-too-much-at-once.html) ([comments](https://discourse.nixos.org/t/nix-flakes-is-an-experiment-that-did-too-much-at-once/32707)) (Samuel Dionne-Riel, September 2023)
- [Experimental does not mean unstable](https://determinate.systems/posts/experimental-does-not-mean-unstable) ([comments](https://discourse.nixos.org/t/experimental-does-not-mean-unstable-detsyss-perspective-on-nix-flakes/32703)) (Graham Christensen, September 2023)
- [The Nix Hour: comparing flakes to traditional Nix](https://www.youtube.com/watch?v=atmoYyBAhF4) (Silvan Mosberger, November 2022)

[^1]: Nix repositories offering only flake entrypoints may be imported using [`flake-inputs`](https://github.com/fricklerhandwerk/flake-inputs).

[^2]: Even in pure mode, reproducibility is [not actually guaranteed](https://discourse.nixos.org/t/nix-flakes-explained-what-they-solve-why-they-matter-and-the-future/72302/7).

[^3]: `nix run github:NixOS/nixpkgs#hello` for non-flake projects may look like `nix-shell -p '(import (builtins.fetchTree "github:NixOS/nixpkgs").outPath { }).hello' --run 'hello'`. A drop-in command `nix-run` using the `nix run` syntax could be defined using a Bash alias like `alias nix-run='run() { $(nix-instantiate --raw --impure --eval --expr "(import <nixpkgs> {}).lib.getExe (import (builtins.fetchTree \"$(cut -d "#" -f 1 <<< "$1")\").outPath { }).$(cut -d "#" -f 2 <<< "$1")"); }; run'`.

[^4]: Flakes default to pure mode, isolating builds from the host environment. This is also called hermetic evaluation, and prevents evaluating (non-network) \[impure\] functions. Flake `inputs` and metadata fields cannot be arbitrary Nix expressions. This is to prevent complex, possibly non-terminating computations. The `outputs` field's function parameter must be specified: it does not support [eta-reduction](https://wiki.haskell.org/Eta_conversion).

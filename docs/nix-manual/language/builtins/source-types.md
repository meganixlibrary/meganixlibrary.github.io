---
title: "Built-ins: Source types"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#source-types"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: Source types

The following source types and associated input attributes are supported.

- `"file"`

  Place a plain file into the Nix store. This is similar to [`builtins.fetchurl`](fetchurl-arg.md)

  - `lastModified` (String, required)

  - `name` (String, required)

  - `narHash` (String, required)

  - `rev` (String, required)

  - `revCount` (String, required)

  - `unpack` (String, required)

  - `url` (String, required)

    Supported protocols:

    - `https`

      > **Example**
      >
      > ```nix
      > fetchTree {
      >   type = "file";
      >   url = "https://example.com/index.html";
      > }
      > ```

    - `http`

      Insecure HTTP transfer for legacy sources.

      > **Warning:** HTTP performs no encryption or authentication. Use a `narHash` known in advance to ensure the output has expected contents.

    - `file`

      A file on the local file system.

      > **Example**
      >
      > ```nix
      > fetchTree {
      >   type = "file";
      >   url = "file:///home/eelco/nix/README.md";
      > }
      > ```

- `"git"`

  Fetch a Git tree and copy it to the Nix store. This is similar to [`builtins.fetchGit`](fetchgit-args.md).

  - `allRefs` (Bool, optional)

    By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

    Whether to fetch all references (eg. branches and tags) of the repository. With this argument being true, it's possible to load a `rev` from *any* `ref`. (Without setting this option, only `rev`s from the specified `ref` are supported).

    Default: `false`

  - `dirtyRev` (String, required)

  - `dirtyShortRev` (String, required)

  - `exportIgnore` (String, required)

  - `keytype` (String, required)

  - `lastModified` (Integer, optional)

    Unix timestamp of the fetched commit.

    If set, pass through the value to the output attribute set. Otherwise, generated from the fetched Git tree.

  - `lfs` (Bool, optional)

    Fetch any [Git LFS](https://git-lfs.com/) files.

    Default: `false`

  - `name` (String, required)

  - `narHash` (String, required)

  - `publicKey` (String, required)

  - `publicKeys` (String, required)

  - `ref` (String, optional)

    By default, this has no effect. This becomes relevant only once `shallow` cloning is disabled.

    A [Git reference](https://git-scm.com/book/en/v2/Git-Internals-Git-References), such as a branch or tag name.

    Default: `"HEAD"`

  - `rev` (String, optional)

    A Git revision; a commit hash.

    Default: the tip of `ref`

  - `revCount` (Integer, optional)

    Number of revisions in the history of the Git repository before the fetched commit.

    If set, pass through the value to the output attribute set. Otherwise, generated from the fetched Git tree.

  - `shallow` (Bool, optional)

    Make a shallow clone when fetching the Git tree. When this is enabled, the options `ref` and `allRefs` have no effect anymore.

    Default: `true`

  - `submodules` (Bool, optional)

    Also fetch submodules if available.

    Default: `false`

  - `url` (String, required)

    The URL formats supported are the same as for Git itself.

    > **Example**
    >
    > ```nix
    > fetchTree {
    >   type = "git";
    >   url = "git@github.com:NixOS/nixpkgs.git";
    > }
    > ```

    > **Note:** If the URL points to a local directory, and no `ref` or `rev` is given, Nix only considers files added to the Git index, as listed by `git ls-files` but uses the *current file contents* of the Git working directory.

  - `verifyCommit` (String, required)

- `"github"`

  - `host` (String, required)

  - `lastModified` (String, required)

  - `narHash` (String, required)

  - `owner` (String, required)

  - `ref` (String, required)

  - `repo` (String, required)

  - `rev` (String, required)

  - `treeHash` (String, required)

- `"gitlab"`

  - `host` (String, required)

  - `lastModified` (String, required)

  - `narHash` (String, required)

  - `owner` (String, required)

  - `ref` (String, required)

  - `repo` (String, required)

  - `rev` (String, required)

  - `treeHash` (String, required)

- `"hg"`

  - `name` (String, required)

  - `narHash` (String, required)

  - `ref` (String, required)

  - `rev` (String, required)

  - `revCount` (String, required)

  - `url` (String, required)

- `"indirect"`

  - `id` (String, required)

  - `narHash` (String, required)

  - `ref` (String, required)

  - `rev` (String, required)

- `"path"`

  - `lastModified` (String, required)

  - `narHash` (String, required)

  - `path` (String, required)

  - `rev` (String, required)

  - `revCount` (String, required)

- `"sourcehut"`

  - `host` (String, required)

  - `lastModified` (String, required)

  - `narHash` (String, required)

  - `owner` (String, required)

  - `ref` (String, required)

  - `repo` (String, required)

  - `rev` (String, required)

  - `treeHash` (String, required)

- `"tarball"`

  Download a tar archive and extract it into the Nix store. This has the same underlying implementation as [`builtins.fetchTarball`](fetchtarball-args.md)

  - `lastModified` (String, required)

  - `name` (String, required)

  - `narHash` (String, required)

  - `rev` (String, required)

  - `revCount` (String, required)

  - `unpack` (String, required)

  - `url` (String, required)

    > **Example**
    >
    > ```nix
    > fetchTree {
    >   type = "tarball";
    >   url = "https://github.com/NixOS/nixpkgs/tarball/nixpkgs-23.11";
    > }
    > ```

The following input types are still subject to change:

- `"path"`
- `"github"`
- `"gitlab"`
- `"sourcehut"`
- `"mercurial"`

*input* can also be a [URL-like reference](../../command-ref/new-cli/nix3-flake.md#flake-references). The additional input types and the URL-like syntax requires the [`flakes` experimental feature](../../development/experimental-features.md#flakes) to be enabled.

> **Example**
>
> Fetch a GitHub repository using the attribute set representation:
>
> ```nix
> builtins.fetchTree {
>   type = "github";
>   owner = "NixOS";
>   repo = "nixpkgs";
>   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
> }
> ```
>
> This evaluates to the following attribute set:
>
> ```nix
> {
>   lastModified = 1686503798;
>   lastModifiedDate = "20230611171638";
>   narHash = "sha256-rA9RqKP9OlBrgGCPvfd5HVAXDOy8k2SmPtB/ijShNXc=";
>   outPath = "/nix/store/l5m6qlvfs9sdw14ja3qbzpglcjlb6j1x-source";
>   rev = "ae2e6b3958682513d28f7d633734571fb18285dd";
>   shortRev = "ae2e6b3";
> }
> ```

> **Example**
>
> Fetch the same GitHub repository using the URL-like syntax:
>
> ```nix
> builtins.fetchTree "github:NixOS/nixpkgs/ae2e6b3958682513d28f7d633734571fb18285dd"
> ```

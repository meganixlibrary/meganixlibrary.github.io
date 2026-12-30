---
title: "nix.conf: Available settings: nix-path"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-nix-path"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: nix-path

List of search paths to use for [lookup path](../../../language/constructs/lookup-path.md) resolution. This setting determines the value of [`builtins.nixPath`](../../../language/builtins/nixpath-list.md) and can be used with [`builtins.findFile`](../../../language/builtins/findfile-search-path-lookup-path.md).

- The configuration setting is overridden by the [`NIX_PATH`](../../env-common.md#nix_path) environment variable.
- `NIX_PATH` is overridden by [specifying the setting as the command line flag](../description.md#command-line-flags) `--nix-path`.
- Any current value is extended by the [`-I` option](../../opt-common.md#-i----include-path) or `--extra-nix-path`.

If the respective paths are accessible, the default values are:

- `$HOME/.nix-defexpr/channels`

  The [user channel link](../../files/default-nix-expression.md#user-channel-link), pointing to the current state of [channels](../../files/channels.md) for the current user.

- `nixpkgs=$NIX_STATE_DIR/profiles/per-user/root/channels/nixpkgs`

  The current state of the `nixpkgs` channel for the `root` user.

- `$NIX_STATE_DIR/profiles/per-user/root/channels`

  The current state of all channels for the `root` user.

These files are set up by the [Nix installer](../../../installation/installing-binary.md). See [`NIX_STATE_DIR`](../../env-common.md#nix_state_dir) for details on the environment variable.

> **Note:** If [restricted evaluation](restrict-eval.md) is enabled, the default value is empty.
>
> If [pure evaluation](pure-eval.md) is enabled, `builtins.nixPath` *always* evaluates to the empty list `[ ]`.

**Default:** *machine-specific*

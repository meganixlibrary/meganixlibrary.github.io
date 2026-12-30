---
title: "nix.conf: Available settings: post-build-hook"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-post-build-hook"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: post-build-hook

Optional. The path to a program to execute after each build.

This option is only settable in the global `nix.conf`, or on the command line by trusted users.

When using the nix-daemon, the daemon executes the hook as `root`. If the nix-daemon is not involved, the hook runs as the user executing the nix-build.

- The hook executes after an evaluation-time build.

- The hook does not execute on substituted paths.

- The hook's output always goes to the user's terminal.

- If the hook fails, the build succeeds but no further builds execute.

- The hook executes synchronously, and blocks other builds from progressing while it runs.

The program executes with no arguments. The program's environment contains the following environment variables:

- `DRV_PATH` The derivation for the built paths.

  Example: `/nix/store/5nihn1a7pa8b25l9zafqaqibznlvvp3f-bash-4.4-p23.drv`

- `OUT_PATHS` Output paths of the built derivation, separated by a space character.

  Example: `/nix/store/l88brggg9hpy96ijds34dlq4n8fan63g-bash-4.4-p23-dev /nix/store/vch71bhyi5akr5zs40k8h2wqxx69j80l-bash-4.4-p23-doc /nix/store/c5cxjywi66iwn9dcx5yvwjkvl559ay6p-bash-4.4-p23-info /nix/store/scz72lskj03ihkcn42ias5mlp4i4gr1k-bash-4.4-p23-man /nix/store/a724znygmd1cac856j3gfsyvih3lw07j-bash-4.4-p23`.

**Default:** *empty*

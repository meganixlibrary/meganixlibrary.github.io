---
title: "nix.conf: Available settings: sandbox-paths"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-sandbox-paths"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: sandbox-paths

A list of paths bind-mounted into Nix sandbox environments. You can use the syntax `target=source` to mount a path in a different location in the sandbox; for instance, `/bin=/nix-bin` mounts the path `/nix-bin` as `/bin` inside the sandbox. If *source* is followed by `?`, then it is not an error if *source* does not exist; for example, `/dev/nvidiactl?` specifies that `/dev/nvidiactl` only be mounted in the sandbox if it exists in the host filesystem.

If the source is in the Nix store, then its closure is added to the sandbox as well.

Depending on how Nix was built, the default value for this option may be empty or provide `/bin/sh` as a bind-mount of `bash`.

**Default:** *empty*

**Deprecated alias:** `build-chroot-dirs`, `build-sandbox-paths`

---
title: "nix.conf: Available settings: nix-shell-always-looks-for-shell-nix"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-nix-shell-always-looks-for-shell-nix"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: nix-shell-always-looks-for-shell-nix

Before Nix 2.24, [`nix-shell`](../../nix-shell.md) would only look at `shell.nix` if it was in the working directory - when no file was specified.

Since Nix 2.24, `nix-shell` always looks for a `shell.nix`, whether that's in the working directory, or in a directory that was passed as an argument.

You may set this to `false` to temporarily revert to the behavior of Nix 2.23 and older.

Using this setting is not recommended. It will be deprecated and removed.

**Default:** `true`

---
title: "nix.conf: Available settings: nix-shell-shebang-arguments-relative-to-script"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-nix-shell-shebang-arguments-relative-to-script"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: nix-shell-shebang-arguments-relative-to-script

Before Nix 2.24, relative file path expressions in arguments in a `nix-shell` shebang were resolved relative to the working directory.

Since Nix 2.24, `nix-shell` resolves these paths in a manner that is relative to the [base directory](../../../glossary.md#base-directory), defined as the script's directory.

You may set this to `false` to temporarily revert to the behavior of Nix 2.23 and older.

Using this setting is not recommended. It will be deprecated and removed.

**Default:** `true`

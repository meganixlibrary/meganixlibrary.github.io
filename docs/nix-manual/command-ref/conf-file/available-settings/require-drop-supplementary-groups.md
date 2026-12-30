---
title: "nix.conf: Available settings: require-drop-supplementary-groups"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-require-drop-supplementary-groups"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: require-drop-supplementary-groups

Following the principle of least privilege, Nix attempts to drop supplementary groups when building with sandboxing.

However this can fail under some circumstances. For example, if the user lacks the `CAP_SETGID` capability. Search `setgroups(2)` for `EPERM` to find more detailed information on this.

If you encounter such a failure, setting this option to `false` enables you to ignore it and continue. But before doing so, you should consider the security implications carefully. Not dropping supplementary groups means the build sandbox is less restricted than intended.

This option defaults to `true` when the user is root (since `root` usually has permissions to call setgroups) and `false` otherwise.

**Default:** `false`

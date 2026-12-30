---
title: "nix.conf: Available settings: http3"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-http3"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: http3

Whether to try enabling HTTP/3 (QUIC). When enabled, Nix requests HTTP/3 and transparently falls back to HTTP/2 or HTTP/1.1 for servers that do not support it. This option has no effect unless the `nix` binary is linked against a libcurl built with HTTP/3 (QUIC) support.

**Default:** `false`

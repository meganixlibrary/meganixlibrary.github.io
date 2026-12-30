---
title: "Release 2.16 (2023-05-31)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/release-notes/rl-2.16.html"
license: "LGPL-2.1-or-later"
nav: "Releases > Release 2.16 (2023-05-31)"
---

# Release 2.16 (2023-05-31)

- Speed-up of downloads from binary caches. The number of parallel downloads (also known as substitutions) has been separated from the [`--max-jobs` setting](../command-ref/conf-file/available-settings/max-jobs.md). The new setting is called [`max-substitution-jobs`](../command-ref/conf-file/available-settings/max-substitution-jobs.md). The number of parallel downloads is now set to 16 by default (previously, the default was 1 due to the coupling to build jobs).

- The function [`builtins.replaceStrings`](../language/builtins/replacestrings-from-to-s.md) is now lazy in the value of its second argument `to`. That is, `to` is only evaluated when its corresponding pattern in `from` is matched in the string `s`.

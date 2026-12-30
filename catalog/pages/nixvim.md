# Nixvim: the pages

Neovim configured with Nix modules: installation on NixOS, Home Manager and standalone, lazy loading, configuration examples, FAQ. The list of options is only on the site. Taken from upstream's branch for NixOS 26.11.

- Source: `nixvim`, kind `ecosystem`, written by the project it describes.
- Pages: 8 in `docs/nixvim/`, 39 kB.
- Licence: MIT, text in [LICENSES/nixvim.txt](../../LICENSES/nixvim.txt).
- Upstream: <https://nix-community.github.io/nixvim/26.11/>, revision `f77d715be35f` of 2026-12-27.

A start page comes first. Then come the pages that the page above them lists, in its order, and then the rest in the order of their paths. What is in a folder is under the page of that folder.

- [Nixvim - A Neovim configuration system for nix](../../docs/nixvim/README.md)
- [Platform-specific options](../../docs/nixvim/platforms/index.md)
  - [Standalone Usage](../../docs/nixvim/platforms/standalone.md)
  - [Legacy Standalone Functions](../../docs/nixvim/platforms/standalone-legacy.md)
- [`user-guide/`](../../docs/nixvim/user-guide/) (4 pages)
  - [User configurations](../../docs/nixvim/user-guide/config-examples.md)
  - [Frequently Asked Questions](../../docs/nixvim/user-guide/faq.md)
  - [Installation](../../docs/nixvim/user-guide/install.md)
  - [Lazy Loading](../../docs/nixvim/user-guide/lazy-loading.md)

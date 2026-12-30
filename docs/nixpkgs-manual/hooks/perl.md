---
title: "Perl"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#setup-hook-perl"
license: "MIT"
---

# Perl

Adds the `lib/perl5/site_perl` subdirectory of each build input to the `PERL5LIB` environment variable. The hook applies when `perl` is in `buildInputs`.

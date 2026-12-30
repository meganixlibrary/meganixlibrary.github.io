---
title: "Nixpkgs packages"
source: "nixpkgs-packages"
url: "https://search.nixos.org/packages?channel=26.11"
license: "MIT"
packages: 152721
---

# Nixpkgs packages

All 152,721 packages of Nixpkgs at commit `2b3e32f383b898dd2d63f0133062d3f176925674`, the one NixOS 26.11 is pinned to in this library. This is upstream's own list, the one behind [search.nixos.org/packages](https://search.nixos.org/packages?channel=26.11): what Nixpkgs offers on `x86_64-linux`, without aliases. A name that only stands for another set is not in it: `python3Packages` is `python314Packages` here.

Every package is one row of a table, and the row starts with its full attribute name:

```
| Attribute | Version | Description | Homepage | Licence | Flags | Main program |
```

- **Attribute**: the name to install it with, as in `environment.systemPackages = [ pkgs.firefox ];` or `nix-shell -p firefox`. Capitals matter. A part of a name that Nix can't read as a plain name is in quotes, as in `emacsPackages."clang-format+"`.
- **Licence**: the SPDX identifier, or the name Nixpkgs gives a licence that has none. `AND`, `OR` and `WITH` are upstream's. Licences with commas between them are a list that upstream gives without saying how they go together.
- **Flags**: `unfree` (needs `nixpkgs.config.allowUnfree`), `broken` (marked as not building), `insecure` (has known vulnerabilities and is refused unless permitted).
- **Main program**: the program that `nix run` and `lib.getExe` start, when the package names one.

## How to search

```sh
# A package by its exact name. Capitals matter: add -i when you aren't sure of them.
grep -rn '^| `firefox` |' docs/nixpkgs-packages

# A package in a set: its name includes the set.
grep -rn '^| `python314Packages.requests` |' docs/nixpkgs-packages

# All names that start with something.
grep -rn '^| `fire' docs/nixpkgs-packages

# Words of a description. A hit is the whole row, so it shows the name and the version too.
grep -rni 'web browser' docs/nixpkgs-packages
```

- Search a description for words, not for punctuation. A character that means something in Markdown, such as `|`, `*`, `[`, `<`, `$` or a backslash, can have a backslash in front of it here.
- Upstream has some sets under more than one name, such as `perlPackages` and `perl5Packages`, so a search by words can find the same package several times.
- Without grep: the pages are in the order of the names. Capitals count as small letters, quotes don't count, and the characters go in the order `+` `-` `.`, digits, `@`, `_`, letters. Each page is named after the first and the last name on it, cut to as many letters as tell it from the pages next to it.

## Top level

[Top-level packages](top-level.md): 25,177 packages on 66 pages. These are installed by their name alone.

## Package sets

127,544 packages in 304 sets. A package in a set is installed with the name of the set in front, such as `python314Packages.requests`. A set inside a set has pages of its own when it holds 100 packages or more, counting those of the sets inside it; a smaller one is in the table of the set around it. The numbers are those of the packages on the set's own pages.

| Set | Packages | Pages |
|---|---|---|
| [`agdaPackages`](sets/agdaPackages.md) | 14 | 1 |
| [`akkuPackages`](sets/akkuPackages.md) | 364 | 1 |
| [`androidenv`](sets/androidenv.md) | 1 | 1 |
| [`androidenv.androidPkgs`](sets/androidenv.androidPkgs.md) | 5 | 1 |
| [`androidenv.androidPkgs.all`](sets/androidenv.androidPkgs.all.md) | 36 | 1 |
| [`androidenv.androidPkgs.all.packages`](sets/androidenv.androidPkgs.all.packages.md) | 321 | 1 |
| [`androidenv.androidPkgs.all.system-images`](sets/androidenv.androidPkgs.all.system-images.md) | 294 | 2 |
| [`androidStudioForPlatformPackages`](sets/androidStudioForPlatformPackages.md) | 2 | 1 |
| [`androidStudioPackages`](sets/androidStudioPackages.md) | 4 | 1 |
| [`ankiAddons`](sets/ankiAddons.md) | 15 | 1 |
| [`apacheHttpdPackages`](sets/apacheHttpdPackages.md) | 22 | 1 |
| [`apacheHttpdPackages_2_4`](sets/apacheHttpdPackages_2_4.md) | 22 | 1 |
| [`aroccPackages`](sets/aroccPackages.md) | 4 | 1 |
| [`arrayUtilities`](sets/arrayUtilities.md) | 5 | 1 |
| [`aspellDicts`](sets/aspellDicts.md) | 91 | 1 |
| [`aurralPlugins`](sets/aurralPlugins.md) | 7 | 1 |
| [`authentik-outposts`](sets/authentik-outposts.md) | 3 | 1 |
| [`azure-cli-extensions`](sets/azure-cli-extensions.md) | 205 | 1 |
| [`azure-sdk-for-cpp`](sets/azure-sdk-for-cpp.md) | 27 | 1 |
| [`bat-extras`](sets/bat-extras.md) | 7 | 1 |
| [`beam27Packages`](sets/beam27Packages.md) | 31 | 1 |
| [`beam28Packages`](sets/beam28Packages.md) | 30 | 1 |
| [`beam29Packages`](sets/beam29Packages.md) | 29 | 1 |
| [`beamMinimal27Packages`](sets/beamMinimal27Packages.md) | 31 | 1 |
| [`beamMinimal28Packages`](sets/beamMinimal28Packages.md) | 30 | 1 |
| [`beamMinimal29Packages`](sets/beamMinimal29Packages.md) | 29 | 1 |
| [`bitscope`](sets/bitscope.md) | 8 | 1 |
| [`buildbot-plugins`](sets/buildbot-plugins.md) | 7 | 1 |
| [`buildbotPackages`](sets/buildbotPackages.md) | 13 | 1 |
| [`bulwark-plugins`](sets/bulwark-plugins.md) | 12 | 1 |
| [`chickenPackages_4`](sets/chickenPackages_4.md) | 11 | 1 |
| [`chickenPackages_5`](sets/chickenPackages_5.md) | 2 | 1 |
| [`chickenPackages_5.chickenEggs`](sets/chickenPackages_5.chickenEggs.md) | 633 | 2 |
| [`chickenPackages_6`](sets/chickenPackages_6.md) | 1 | 1 |
| [`chickenPackages_6.chickenEggs`](sets/chickenPackages_6.chickenEggs.md) | 349 | 2 |
| [`coolercontrol`](sets/coolercontrol.md) | 3 | 1 |
| [`coreboot-toolchain`](sets/coreboot-toolchain.md) | 6 | 1 |
| [`CuboCore`](sets/CuboCore.md) | 22 | 1 |
| [`cudaPackages`](sets/cudaPackages.md) | 93 | 1 |
| [`cutterPlugins`](sets/cutterPlugins.md) | 3 | 1 |
| [`cygwin`](sets/cygwin.md) | 6 | 1 |
| [`dartHooks`](sets/dartHooks.md) | 4 | 1 |
| [`darwin`](sets/darwin.md) | 124 | 1 |
| [`deadbeefPlugins`](sets/deadbeefPlugins.md) | 8 | 1 |
| [`dhallPackages`](sets/dhallPackages.md) | 4 | 1 |
| [`dictdDBs`](sets/dictdDBs.md) | 13 | 1 |
| [`dockapps`](sets/dockapps.md) | 7 | 1 |
| [`dotnetCorePackages`](sets/dotnetCorePackages.md) | 141 | 1 |
| [`dotnetPackages`](sets/dotnetPackages.md) | 20 | 1 |
| [`dprint-plugins`](sets/dprint-plugins.md) | 14 | 1 |
| [`driversi686Linux`](sets/driversi686Linux.md) | 7 | 1 |
| [`dwarf-fortress-packages`](sets/dwarf-fortress-packages.md) | 31 | 1 |
| [`eclipses`](sets/eclipses.md) | 34 | 1 |
| [`elasticsearchPlugins`](sets/elasticsearchPlugins.md) | 9 | 1 |
| [`elmPackages`](sets/elmPackages.md) | 20 | 1 |
| [`emacsPackages`](sets/emacsPackages.md) | 6,845 | 14 |
| [`emiluaPlugins`](sets/emiluaPlugins.md) | 9 | 1 |
| [`emscriptenPackages`](sets/emscriptenPackages.md) | 4 | 1 |
| [`enlightenment`](sets/enlightenment.md) | 8 | 1 |
| [`error-inject`](sets/error-inject.md) | 3 | 1 |
| [`factorPackages`](sets/factorPackages.md) | 7 | 1 |
| [`factorPackages-0_100`](sets/factorPackages-0_100.md) | 7 | 1 |
| [`factorPackages-0_101`](sets/factorPackages-0_101.md) | 7 | 1 |
| [`factorPackages-0_102`](sets/factorPackages-0_102.md) | 7 | 1 |
| [`factorPackages-0_99`](sets/factorPackages-0_99.md) | 7 | 1 |
| [`fedora-backgrounds`](sets/fedora-backgrounds.md) | 7 | 1 |
| [`fishPlugins`](sets/fishPlugins.md) | 42 | 1 |
| [`flutterPackages`](sets/flutterPackages.md) | 9 | 1 |
| [`flutterPackages-bin`](sets/flutterPackages-bin.md) | 9 | 1 |
| [`freebsd`](sets/freebsd.md) | 200 | 1 |
| [`freshrss-extensions`](sets/freshrss-extensions.md) | 7 | 1 |
| [`gancioPlugins`](sets/gancioPlugins.md) | 1 | 1 |
| [`gaugePlugins`](sets/gaugePlugins.md) | 8 | 1 |
| [`gawkextlib`](sets/gawkextlib.md) | 17 | 1 |
| [`gccNGPackages`](sets/gccNGPackages.md) | 25 | 1 |
| [`gccNGPackages_15`](sets/gccNGPackages_15.md) | 25 | 1 |
| [`gccNGPackages_16`](sets/gccNGPackages_16.md) | 25 | 1 |
| [`ghidra-extensions`](sets/ghidra-extensions.md) | 14 | 1 |
| [`gimpPlugins`](sets/gimpPlugins.md) | 4 | 1 |
| [`gnat13Packages`](sets/gnat13Packages.md) | 22 | 1 |
| [`gnat14Packages`](sets/gnat14Packages.md) | 22 | 1 |
| [`gnat15Packages`](sets/gnat15Packages.md) | 22 | 1 |
| [`gnat16Packages`](sets/gnat16Packages.md) | 21 | 1 |
| [`gnatPackages`](sets/gnatPackages.md) | 21 | 1 |
| [`gnome`](sets/gnome.md) | 2 | 1 |
| [`gnomeExtensions`](sets/gnomeExtensions.md) | 1,529 | 7 |
| [`gnuradioPackages`](sets/gnuradioPackages.md) | 5 | 1 |
| [`godotPackages`](sets/godotPackages.md) | 6 | 1 |
| [`godotPackages_4`](sets/godotPackages_4.md) | 6 | 1 |
| [`godotPackages_4_3`](sets/godotPackages_4_3.md) | 6 | 1 |
| [`godotPackages_4_4`](sets/godotPackages_4_4.md) | 6 | 1 |
| [`godotPackages_4_5`](sets/godotPackages_4_5.md) | 6 | 1 |
| [`godotPackages_4_6`](sets/godotPackages_4_6.md) | 6 | 1 |
| [`godotPackages_4_7`](sets/godotPackages_4_7.md) | 6 | 1 |
| [`godotPackages_4_8`](sets/godotPackages_4_8.md) | 6 | 1 |
| [`graalvmPackages`](sets/graalvmPackages.md) | 9 | 1 |
| [`grafanaPlugins`](sets/grafanaPlugins.md) | 42 | 1 |
| [`graylogPlugins`](sets/graylogPlugins.md) | 20 | 1 |
| [`gst_all_1`](sets/gst_all_1.md) | 17 | 1 |
| [`hareThirdParty`](sets/hareThirdParty.md) | 8 | 1 |
| [`haskell`](sets/haskell.md) | 40 | 1 |
| [`haskellPackages`](sets/haskellPackages.md) | 19,598 | 58 |
| [`haxePackages`](sets/haxePackages.md) | 9 | 1 |
| [`home-assistant-custom-components`](sets/home-assistant-custom-components.md) | 123 | 1 |
| [`home-assistant-custom-lovelace-modules`](sets/home-assistant-custom-lovelace-modules.md) | 56 | 1 |
| [`home-assistant-themes`](sets/home-assistant-themes.md) | 2 | 1 |
| [`hunspellDicts`](sets/hunspellDicts.md) | 130 | 1 |
| [`hunspellDictsChromium`](sets/hunspellDictsChromium.md) | 14 | 1 |
| [`hyphenDicts`](sets/hyphenDicts.md) | 143 | 1 |
| [`hyprlandPlugins`](sets/hyprlandPlugins.md) | 12 | 1 |
| [`ibus-engines`](sets/ibus-engines.md) | 18 | 1 |
| [`icingaweb2Modules`](sets/icingaweb2Modules.md) | 5 | 1 |
| [`idris2Packages`](sets/idris2Packages.md) | 4 | 1 |
| [`idrisPackages`](sets/idrisPackages.md) | 83 | 1 |
| [`indi-3rdparty`](sets/indi-3rdparty.md) | 54 | 1 |
| [`inkscape-extensions`](sets/inkscape-extensions.md) | 6 | 1 |
| [`interception-tools-plugins`](sets/interception-tools-plugins.md) | 2 | 1 |
| [`iosevka-comfy`](sets/iosevka-comfy.md) | 12 | 1 |
| [`ioskeley-mono`](sets/ioskeley-mono.md) | 6 | 1 |
| [`isabelle-components`](sets/isabelle-components.md) | 1 | 1 |
| [`itgmaniaPackages`](sets/itgmaniaPackages.md) | 6 | 1 |
| [`javaPackages`](sets/javaPackages.md) | 37 | 1 |
| [`jetbrains`](sets/jetbrains.md) | 8 | 1 |
| [`jsonSchemaCatalogs`](sets/jsonSchemaCatalogs.md) | 3 | 1 |
| [`kakounePlugins`](sets/kakounePlugins.md) | 30 | 1 |
| [`kdePackages`](sets/kdePackages.md) | 533 | 3 |
| [`keycloakPlugins`](sets/keycloakPlugins.md) | 17 | 1 |
| [`kicadAddons`](sets/kicadAddons.md) | 2 | 1 |
| [`kodiPackages`](sets/kodiPackages.md) | 88 | 1 |
| [`kubernetes-helmPlugins`](sets/kubernetes-helmPlugins.md) | 9 | 1 |
| [`leanPackages`](sets/leanPackages.md) | 11 | 1 |
| [`libretro`](sets/libretro.md) | 118 | 1 |
| [`libsForQt5`](sets/libsForQt5.md) | 97 | 1 |
| [`linphonePackages`](sets/linphonePackages.md) | 16 | 1 |
| [`linuxKernel`](sets/linuxKernel.md) | 13 | 1 |
| [`linuxKernel.packages.linux_6_1`](sets/linuxKernel.packages.linux_6_1.md) | 164 | 1 |
| [`linuxKernel.packages.linux_6_12`](sets/linuxKernel.packages.linux_6_12.md) | 165 | 1 |
| [`linuxKernel.packages.linux_6_18`](sets/linuxKernel.packages.linux_6_18.md) | 165 | 1 |
| [`linuxKernel.packages.linux_6_6`](sets/linuxKernel.packages.linux_6_6.md) | 164 | 1 |
| [`linuxKernel.packages.linux_7_3`](sets/linuxKernel.packages.linux_7_3.md) | 165 | 1 |
| [`linuxKernel.packages.linux_7_4`](sets/linuxKernel.packages.linux_7_4.md) | 165 | 1 |
| [`linuxKernel.packages.linux_xanmod`](sets/linuxKernel.packages.linux_xanmod.md) | 165 | 1 |
| [`linuxKernel.packages.linux_xanmod_latest`](sets/linuxKernel.packages.linux_xanmod_latest.md) | 165 | 1 |
| [`linuxKernel.packages.linux_xanmod_stable`](sets/linuxKernel.packages.linux_xanmod_stable.md) | 165 | 1 |
| [`linuxKernel.packages.linux_zen`](sets/linuxKernel.packages.linux_zen.md) | 165 | 1 |
| [`linuxPackages`](sets/linuxPackages.md) | 165 | 1 |
| [`linuxPackages_latest`](sets/linuxPackages_latest.md) | 165 | 1 |
| [`linuxPackages_xanmod`](sets/linuxPackages_xanmod.md) | 165 | 1 |
| [`linuxPackages_xanmod_latest`](sets/linuxPackages_xanmod_latest.md) | 165 | 1 |
| [`linuxPackages_xanmod_stable`](sets/linuxPackages_xanmod_stable.md) | 165 | 1 |
| [`linuxPackages_zen`](sets/linuxPackages_zen.md) | 165 | 1 |
| [`lixPackageSets`](sets/lixPackageSets.md) | 90 | 1 |
| [`llvmPackages`](sets/llvmPackages.md) | 44 | 1 |
| [`llvmPackages_18`](sets/llvmPackages_18.md) | 37 | 1 |
| [`llvmPackages_19`](sets/llvmPackages_19.md) | 38 | 1 |
| [`llvmPackages_20`](sets/llvmPackages_20.md) | 44 | 1 |
| [`llvmPackages_21`](sets/llvmPackages_21.md) | 44 | 1 |
| [`llvmPackages_22`](sets/llvmPackages_22.md) | 44 | 1 |
| [`llvmPackages_23`](sets/llvmPackages_23.md) | 44 | 1 |
| [`lohit-fonts`](sets/lohit-fonts.md) | 17 | 1 |
| [`lomiri`](sets/lomiri.md) | 49 | 1 |
| [`lomiri-qt6`](sets/lomiri-qt6.md) | 25 | 1 |
| [`lua51Packages`](sets/lua51Packages.md) | 212 | 1 |
| [`lua52Packages`](sets/lua52Packages.md) | 212 | 1 |
| [`lua53Packages`](sets/lua53Packages.md) | 212 | 1 |
| [`lua54Packages`](sets/lua54Packages.md) | 212 | 1 |
| [`lua55Packages`](sets/lua55Packages.md) | 212 | 1 |
| [`luajitPackages`](sets/luajitPackages.md) | 212 | 1 |
| [`lumina`](sets/lumina.md) | 3 | 1 |
| [`lxqt`](sets/lxqt.md) | 36 | 1 |
| [`magnetophonDSP`](sets/magnetophonDSP.md) | 10 | 1 |
| [`mailmanPackages`](sets/mailmanPackages.md) | 6 | 1 |
| [`maple-mono`](sets/maple-mono.md) | 44 | 1 |
| [`matrix-synapse-plugins`](sets/matrix-synapse-plugins.md) | 7 | 1 |
| [`minecraftServers`](sets/minecraftServers.md) | 24 | 1 |
| [`mkspiffs-presets`](sets/mkspiffs-presets.md) | 3 | 1 |
| [`mopidyPackages`](sets/mopidyPackages.md) | 24 | 1 |
| [`mplus-outline-fonts`](sets/mplus-outline-fonts.md) | 2 | 1 |
| [`mpvScripts`](sets/mpvScripts.md) | 68 | 1 |
| [`multitran`](sets/multitran.md) | 6 | 1 |
| [`nagiosPlugins`](sets/nagiosPlugins.md) | 14 | 1 |
| [`navidromePlugins`](sets/navidromePlugins.md) | 6 | 1 |
| [`nerd-fonts`](sets/nerd-fonts.md) | 72 | 1 |
| [`netboxPlugins`](sets/netboxPlugins.md) | 30 | 1 |
| [`netbsd`](sets/netbsd.md) | 53 | 1 |
| [`nginxModules`](sets/nginxModules.md) | 45 | 1 |
| [`nixDependencies`](sets/nixDependencies.md) | 2 | 1 |
| [`nixops_unstablePlugins`](sets/nixops_unstablePlugins.md) | 6 | 1 |
| [`nixos-artwork`](sets/nixos-artwork.md) | 37 | 1 |
| [`nixVersions`](sets/nixVersions.md) | 6 | 1 |
| [`nltk-data`](sets/nltk-data.md) | 120 | 1 |
| [`npmHooks`](sets/npmHooks.md) | 3 | 1 |
| [`nushellPlugins`](sets/nushellPlugins.md) | 12 | 1 |
| [`nvidiaCtkPackages`](sets/nvidiaCtkPackages.md) | 3 | 1 |
| [`nvtopPackages`](sets/nvtopPackages.md) | 12 | 1 |
| [`obs-studio-plugins`](sets/obs-studio-plugins.md) | 54 | 1 |
| [`ocamlPackages`](sets/ocamlPackages.md) | 1,250 | 4 |
| [`ocamlPackages.janeStreet`](sets/ocamlPackages.janeStreet.md) | 176 | 1 |
| [`ocamlPackages_latest`](sets/ocamlPackages_latest.md) | 1,250 | 4 |
| [`ocamlPackages_latest.janeStreet`](sets/ocamlPackages_latest.janeStreet.md) | 176 | 1 |
| [`octave-kernel`](sets/octave-kernel.md) | 1 | 1 |
| [`octavePackages`](sets/octavePackages.md) | 62 | 1 |
| [`octodns-providers`](sets/octodns-providers.md) | 10 | 1 |
| [`open-music-kontrollers`](sets/open-music-kontrollers.md) | 11 | 1 |
| [`openbaoPlugins`](sets/openbaoPlugins.md) | 23 | 1 |
| [`openbsd`](sets/openbsd.md) | 101 | 1 |
| [`openlilylib-fonts`](sets/openlilylib-fonts.md) | 15 | 1 |
| [`openraPackages_2019`](sets/openraPackages_2019.md) | 16 | 1 |
| [`openscadPackages`](sets/openscadPackages.md) | 4 | 1 |
| [`opentelemetry-collector-releases`](sets/opentelemetry-collector-releases.md) | 4 | 1 |
| [`optifinePackages`](sets/optifinePackages.md) | 43 | 1 |
| [`pantheon`](sets/pantheon.md) | 82 | 1 |
| [`papermcServers`](sets/papermcServers.md) | 30 | 1 |
| [`passExtensions`](sets/passExtensions.md) | 8 | 1 |
| [`perl5Packages`](sets/perl5Packages.md) | 1,934 | 6 |
| [`perlPackages`](sets/perlPackages.md) | 1,934 | 6 |
| [`php83Extensions`](sets/php83Extensions.md) | 111 | 1 |
| [`php83Packages`](sets/php83Packages.md) | 16 | 1 |
| [`php84Extensions`](sets/php84Extensions.md) | 111 | 1 |
| [`php84Packages`](sets/php84Packages.md) | 16 | 1 |
| [`php85Extensions`](sets/php85Extensions.md) | 110 | 1 |
| [`php85Packages`](sets/php85Packages.md) | 16 | 1 |
| [`php86Extensions`](sets/php86Extensions.md) | 110 | 1 |
| [`php86Packages`](sets/php86Packages.md) | 16 | 1 |
| [`phpExtensions`](sets/phpExtensions.md) | 110 | 1 |
| [`phpPackages`](sets/phpPackages.md) | 16 | 1 |
| [`poetryPlugins`](sets/poetryPlugins.md) | 6 | 1 |
| [`postgresql15Packages`](sets/postgresql15Packages.md) | 77 | 1 |
| [`postgresql16Packages`](sets/postgresql16Packages.md) | 77 | 1 |
| [`postgresql17Packages`](sets/postgresql17Packages.md) | 77 | 1 |
| [`postgresql18Packages`](sets/postgresql18Packages.md) | 77 | 1 |
| [`postgresql19Packages`](sets/postgresql19Packages.md) | 77 | 1 |
| [`postgresqlPackages`](sets/postgresqlPackages.md) | 77 | 1 |
| [`pulumiPackages`](sets/pulumiPackages.md) | 15 | 1 |
| [`python313Packages`](sets/python313Packages.md) | 11,583 | 34 |
| [`python313Packages.tree-sitter-grammars`](sets/python313Packages.tree-sitter-grammars.md) | 329 | 1 |
| [`python314Packages`](sets/python314Packages.md) | 11,582 | 34 |
| [`python314Packages.tree-sitter-grammars`](sets/python314Packages.tree-sitter-grammars.md) | 329 | 1 |
| [`pythonDocs`](sets/pythonDocs.md) | 3 | 1 |
| [`qt5`](sets/qt5.md) | 41 | 1 |
| [`qt6`](sets/qt6.md) | 41 | 1 |
| [`qt6Packages`](sets/qt6Packages.md) | 99 | 1 |
| [`reaction-plugins`](sets/reaction-plugins.md) | 4 | 1 |
| [`reposilitePlugins`](sets/reposilitePlugins.md) | 5 | 1 |
| [`rizinPlugins`](sets/rizinPlugins.md) | 3 | 1 |
| [`rocmPackages`](sets/rocmPackages.md) | 85 | 1 |
| [`rocqPackages`](sets/rocqPackages.md) | 116 | 1 |
| [`roundcubePlugins`](sets/roundcubePlugins.md) | 5 | 1 |
| [`rPackages`](sets/rPackages.md) | 35,146 | 73 |
| [`rubyPackages`](sets/rubyPackages.md) | 423 | 1 |
| [`rubyPackages_3_4`](sets/rubyPackages_3_4.md) | 423 | 1 |
| [`rubyPackages_4_0`](sets/rubyPackages_4_0.md) | 423 | 1 |
| [`rxvt-unicode-plugins`](sets/rxvt-unicode-plugins.md) | 9 | 1 |
| [`sbclPackages`](sets/sbclPackages.md) | 4,704 | 6 |
| [`scx`](sets/scx.md) | 3 | 1 |
| [`selinuxPackages`](sets/selinuxPackages.md) | 11 | 1 |
| [`skawarePackages`](sets/skawarePackages.md) | 19 | 1 |
| [`skkDictionaries`](sets/skkDictionaries.md) | 23 | 1 |
| [`steampipePackages`](sets/steampipePackages.md) | 3 | 1 |
| [`sublime3Packages`](sets/sublime3Packages.md) | 2 | 1 |
| [`supercolliderPlugins`](sets/supercolliderPlugins.md) | 1 | 1 |
| [`sway-contrib`](sets/sway-contrib.md) | 2 | 1 |
| [`swiftPackages`](sets/swiftPackages.md) | 35 | 1 |
| [`szurubooru`](sets/szurubooru.md) | 2 | 1 |
| [`tcl8Packages`](sets/tcl8Packages.md) | 41 | 1 |
| [`tcl9Packages`](sets/tcl9Packages.md) | 41 | 1 |
| [`terraform-providers`](sets/terraform-providers.md) | 168 | 1 |
| [`testSignedPackages`](sets/testSignedPackages.md) | 4 | 1 |
| [`tex-gyre`](sets/tex-gyre.md) | 8 | 1 |
| [`tex-gyre-math`](sets/tex-gyre-math.md) | 4 | 1 |
| [`texlivePackages`](sets/texlivePackages.md) | 4,761 | 12 |
| [`tflint-plugins`](sets/tflint-plugins.md) | 2 | 1 |
| [`thunderbirdPackages`](sets/thunderbirdPackages.md) | 4 | 1 |
| [`tmuxPlugins`](sets/tmuxPlugins.md) | 63 | 1 |
| [`translatelocally-models`](sets/translatelocally-models.md) | 31 | 1 |
| [`tree-sitter-grammars`](sets/tree-sitter-grammars.md) | 334 | 1 |
| [`typstPackages`](sets/typstPackages.md) | 6,488 | 20 |
| [`ubootPythonTools`](sets/ubootPythonTools.md) | 4 | 1 |
| [`uefitoolPackages`](sets/uefitoolPackages.md) | 2 | 1 |
| [`unixodbcDrivers`](sets/unixodbcDrivers.md) | 7 | 1 |
| [`unixtools`](sets/unixtools.md) | 34 | 1 |
| [`ut2004Packages`](sets/ut2004Packages.md) | 3 | 1 |
| [`valeStyles`](sets/valeStyles.md) | 8 | 1 |
| [`vdrPlugins`](sets/vdrPlugins.md) | 17 | 1 |
| [`vimPlugins`](sets/vimPlugins.md) | 2,021 | 5 |
| [`vimPlugins.nvim-treesitter-parsers`](sets/vimPlugins.nvim-treesitter-parsers.md) | 319 | 1 |
| [`vscode-extensions`](sets/vscode-extensions.md) | 511 | 2 |
| [`wayfirePlugins`](sets/wayfirePlugins.md) | 3 | 1 |
| [`webos`](sets/webos.md) | 3 | 1 |
| [`weechatScripts`](sets/weechatScripts.md) | 15 | 1 |
| [`windows`](sets/windows.md) | 9 | 1 |
| [`wine64Packages`](sets/wine64Packages.md) | 13 | 1 |
| [`winePackages`](sets/winePackages.md) | 13 | 1 |
| [`wineWow64Packages`](sets/wineWow64Packages.md) | 13 | 1 |
| [`wordpressPackages`](sets/wordpressPackages.md) | 57 | 1 |
| [`yaziPlugins`](sets/yaziPlugins.md) | 62 | 1 |
| [`zabbix`](sets/zabbix.md) | 9 | 1 |
| [`zabbix60`](sets/zabbix60.md) | 9 | 1 |
| [`zabbix70`](sets/zabbix70.md) | 9 | 1 |
| [`zabbix74`](sets/zabbix74.md) | 9 | 1 |
| [`zathuraPkgs`](sets/zathuraPkgs.md) | 7 | 1 |
| [`zellijPlugins`](sets/zellijPlugins.md) | 7 | 1 |
| [`zigPackages`](sets/zigPackages.md) | 4 | 1 |
| [`zncModules`](sets/zncModules.md) | 9 | 1 |

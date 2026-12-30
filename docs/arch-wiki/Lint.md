---
title: "Lint"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lint"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 886590
updated: "2026-10-01"
---

# Lint

**Related articles**

- [Language Server Protocol](Language_Server_Protocol.md)
- [Debug adapter protocol](Debug_adapter_protocol.md)
- [Formatter](Formatter.md)

[Linting](https://en.wikipedia.org/wiki/Lint_%28software%29) is the process of running a program that will analyse code for potential errors.

Linters can be installed natively using the following packages. If your programming language is not in the list, search in the Arch [official repositories](https://wiki.archlinux.org/title/Official_repositories) or in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

> **Tip:** If you want live linting suggestions inside your text editor, see [Language Server Protocol](Language_Server_Protocol.md) page.

| Language | Linters | Linter packages |
|---|---|---|
| Ada/SPARK |  |  |
| Angular | [eslint](https://eslint.org/) | [eslint](https://archlinux.org/packages/?name=eslint) |
| Ansible | [ansible-lint](https://docs.ansible.com/projects/lint/) | [ansible-lint](https://archlinux.org/packages/?name=ansible-lint) |
| Arduino | [arduino-lint](https://github.com/arduino/arduino-lint) |  |
| Assembly |  |  |
| Astrojs | [eslint](https://eslint.org/) | [eslint](https://archlinux.org/packages/?name=eslint) |
| Autotools |  |  |
| AWK | [gawk --lint](https://www.gnu.org/software/gawk/manual/html_node/Options.html#index-_002dl-option-1) | [gawk](https://archlinux.org/packages/?name=gawk) |
| Bash | [shellcheck](https://www.shellcheck.net/), [shellharden](https://github.com/anordal/shellharden) | [shellcheck](https://archlinux.org/packages/?name=shellcheck), [shellharden](https://archlinux.org/packages/?name=shellharden) |
| Bazel | [buildifier](https://github.com/bazelbuild/buildtools/blob/main/buildifier/README.md#linter) | [buildifier](https://aur.archlinux.org/packages/buildifier/) (AUR) |
| Bicep | [bicep](https://github.com/Azure/bicep) | [bicep](https://aur.archlinux.org/packages/bicep/) (AUR) |
| C# |  |  |
| C3 |  |  |
| C, C++, Objective-C | [clang-tidy](https://clangd.llvm.org), [clangd-tidy](https://github.com/lljbash/clangd-tidy), [cppcheck](https://github.com/danmar/cppcheck), [cpplint](https://github.com/cpplint/cpplint) | [clang](https://archlinux.org/packages/?name=clang), [clangd-tidy](https://archlinux.org/packages/?name=clangd-tidy), [cppcheck](https://archlinux.org/packages/?name=cppcheck), [python-cpplint](https://aur.archlinux.org/packages/python-cpplint/) (AUR) |
| Cabal | [cabal check](https://cabal.readthedocs.io/en/stable/cabal-commands.html#cabal-check), [stan](https://github.com/kowainik/stan) | [cabal-install](https://archlinux.org/packages/?name=cabal-install), [haskell-stan](https://aur.archlinux.org/packages/haskell-stan/) (AUR) |
| Clojure | [clj-kondo](https://github.com/clj-kondo/clj-kondo) | [clj-kondo-bin](https://aur.archlinux.org/packages/clj-kondo-bin/) (AUR) |
| CMake | [cmake-lint](https://github.com/cmake-lint/cmake-lint) | [cmake-lint](https://aur.archlinux.org/packages/cmake-lint/) (AUR) |
| Crystal | [ameba](https://github.com/crystal-ameba/ameba) | [ameba](https://archlinux.org/packages/?name=ameba) |
| CSS, LESS, SASS | [eslint](https://eslint.org/), [stylelint](https://stylelint.io/), [biome](https://biomejs.dev/) | [eslint](https://archlinux.org/packages/?name=eslint), [stylelint](https://aur.archlinux.org/packages/stylelint/) (AUR), [biome](https://archlinux.org/packages/?name=biome) |
| D | [dscanner](https://github.com/dlang-community/D-Scanner) | [dscanner](https://archlinux.org/packages/?name=dscanner) |
| Dart | [linter](https://github.com/dart-lang/sdk/tree/main/pkg/linter) | [dart](https://archlinux.org/packages/?name=dart) |
| Dhall | [dhall lint](https://dhall-lang.org/) | [dhall](https://archlinux.org/packages/?name=dhall) |
| Dockerfile, Dockercompose | [dockle](https://github.com/goodwithtech/dockle), [hadolint](https://github.com/hadolint/hadolint) | [dockle](https://aur.archlinux.org/packages/dockle/) (AUR), [hadolint-bin](https://aur.archlinux.org/packages/hadolint-bin/) (AUR) |
| DOT |  |  |
| Elixir | [credo](https://github.com/rrrene/credo) |  |
| Elm | [elm-review](https://github.com/jfmengels/elm-review) |  |
| Erlang | [erlang](https://www.erlang.org/) | [erlang](https://archlinux.org/packages/?name=erlang) |
| F# | [fsharplint](https://fsprojects.github.io/FSharpLint/) | [fsharplint-bin](https://aur.archlinux.org/packages/fsharplint-bin/) (AUR) |
| Fennel |  |  |
| Fish |  |  |
| Flow | [flow](https://flow.org/) | [flow](https://aur.archlinux.org/packages/flow/) (AUR) |
| Fortran | [fortitude](https://github.com/PlasmaFAIR/fortitude) | [fortitude-bin](https://aur.archlinux.org/packages/fortitude-bin/) (AUR) |
| GDScript | [gdtoolkit](https://github.com/Scony/godot-gdscript-toolkit) | [python-gdtoolkit](https://aur.archlinux.org/packages/python-gdtoolkit/) (AUR) |
| General purpose | [megalinter](https://megalinter.io) |  |
| Gleam | [gleam check](https://github.com/gleam-lang/gleam) | [gleam](https://archlinux.org/packages/?name=gleam) |
| GOlang | [revive](https://revive.run/), [staticcheck](https://staticcheck.dev/) | [revive](https://archlinux.org/packages/?name=revive), [staticcheck](https://archlinux.org/packages/?name=staticcheck) |
| GraphQL | [biome](https://biomejs.dev/), [graphql-schema-linter](https://github.com/cjoudrey/graphql-schema-linter) | [biome](https://archlinux.org/packages/?name=biome) |
| Groovy | [groovy-lint](https://github.com/nvuillam/npm-groovy-lint) |  |
| Haskell | [hlint](https://github.com/ndmitchell/hlint), [stan](https://github.com/kowainik/stan) | [hlint](https://archlinux.org/packages/?name=hlint), [haskell-stan](https://aur.archlinux.org/packages/haskell-stan/) (AUR) |
| Haxe | [haxe-checkstyle](https://github.com/HaxeCheckstyle/haxe-checkstyle) |  |
| HTML | [tidy](https://www.html-tidy.org/), [htmlhint](https://htmlhint.com/), [biome](https://biomejs.dev/) | [tidy](https://archlinux.org/packages/?name=tidy), [htmlhint](https://aur.archlinux.org/packages/htmlhint/) (AUR), [biome](https://archlinux.org/packages/?name=biome) |
| Janet | [janet --flycheck](https://janet-lang.org/1.41.1/docs/linting.html) | [janet](https://archlinux.org/packages/?name=janet) |
| Java | [checkstyle](https://checkstyle.sourceforge.io/) | [checkstyle](https://aur.archlinux.org/packages/checkstyle/) (AUR) |
| JavaScript | [eslint](https://eslint.org/), [biome](https://biomejs.dev/), [oxlint](https://oxc.rs/#feature-linter), [deno lint](https://docs.deno.com/runtime/reference/cli/lint/) | [eslint](https://archlinux.org/packages/?name=eslint), [biome](https://archlinux.org/packages/?name=biome), [oxlint](https://aur.archlinux.org/packages/oxlint/) (AUR), [deno](https://archlinux.org/packages/?name=deno) |
| JSON | [biome](https://biomejs.dev/) | [biome](https://archlinux.org/packages/?name=biome) |
| Julia | [ReLint](https://github.com/julia-vscode/StaticLint.jl) |  |
| Just |  |  |
| KDL |  |  |
| Kotlin | [ktlint](https://github.com/pinterest/ktlint) | [ktlint](https://archlinux.org/packages/?name=ktlint) |
| Kubernetes | [KubeLinter](https://github.com/stackrox/kube-linter) | [kube-linter](https://archlinux.org/packages/?name=kube-linter) |
| Lean |  |  |
| Lua | [luacheck](https://github.com/lunarmodules/luacheck), [selene](https://github.com/Kampfkarren/selene) | [luacheck](https://archlinux.org/packages/?name=luacheck), [selene](https://archlinux.org/packages/?name=selene) |
| Makefile | [checkmake](https://github.com/checkmake/checkmake), [mbake](https://github.com/EbodShojaei/bake) | [checkmake-bin](https://aur.archlinux.org/packages/checkmake-bin/) (AUR), [mbake](https://aur.archlinux.org/packages/mbake/) (AUR) |
| Markdown | [markdownlint](https://github.com/markdownlint/markdownlint), [mado](https://github.com/akiomik/mado), [rumdl](https://github.com/rvben/rumdl) | [markdownlint](https://archlinux.org/packages/?name=markdownlint), [mado](https://archlinux.org/packages/?name=mado), [rumdl](https://archlinux.org/packages/?name=rumdl) |
| Meson | [muon analyze](https://docs.muon.build/features.html#muon-analyze) | [muon-meson](https://aur.archlinux.org/packages/muon-meson/) (AUR) |
| Mojo |  |  |
| Natural language | [typos](https://github.com/crate-ci/typos), [codespell](https://github.com/codespell-project/codespell) | [typos](https://archlinux.org/packages/?name=typos), [codespell](https://archlinux.org/packages/?name=codespell) |
| Nginx | [Gixy-Next](https://gixy.io/) | [gixy-next](https://aur.archlinux.org/packages/gixy-next/) (AUR) |
| Nickel |  |  |
| Nim | [nim check](https://github.com/nim-lang/Nim) | [nim](https://archlinux.org/packages/?name=nim) |
| nix | [statix](https://github.com/oppiliappan/statix) | [statix-git](https://aur.archlinux.org/packages/statix-git/) (AUR) |
| Nushell | [nu-check](https://www.nushell.sh/commands/docs/nu-check.html) | [nushell](https://archlinux.org/packages/?name=nushell) |
| OCaml, Reason | [typerex](https://www.typerex.org/) | [ocaml-typerex](https://aur.archlinux.org/packages/ocaml-typerex/) (AUR) |
| Odin | [odin check](https://odin-lang.org/) | [odin](https://archlinux.org/packages/?name=odin) |
| OmniSharp | [omnisharp](https://github.com/OmniSharp/omnisharp-roslyn) | [omnisharp-roslyn](https://aur.archlinux.org/packages/omnisharp-roslyn/) (AUR) |
| Perl | [perlcritic](https://metacpan.org/pod/perlcritic) | [perl-perl-critic](https://archlinux.org/packages/?name=perl-perl-critic) |
| PHP | [psalm](https://psalm.dev/), [noverify](https://github.com/VKCOM/noverify), [PHPStan](https://phpstan.org/) | [psalm](https://archlinux.org/packages/?name=psalm), [noverify](https://aur.archlinux.org/packages/noverify/) (AUR), [phpstan-bin](https://aur.archlinux.org/packages/phpstan-bin/) (AUR) |
| Pkl |  |  |
| Pony |  |  |
| PowerShell | [megalinter](https://megalinter.io) |  |
| PureScript | [purescript-whine](https://github.com/collegevine/purescript-whine) |  |
| Python | [ruff](https://docs.astral.sh/ruff/) | [ruff](https://archlinux.org/packages/?name=ruff) |
| QML | [qmllint](https://doc.qt.io/qt-6/qtqml-tooling-qmllint.html) | [qt5-declarative](https://archlinux.org/packages/?name=qt5-declarative) |
| R | [lintr](https://lintr.r-lib.org/) | [r-lintr](https://aur.archlinux.org/packages/r-lintr/) (AUR) |
| Racket | [racket-review](https://github.com/Bogdanp/racket-review) |  |
| ReScript | [rescript-linter](https://github.com/plow-technologies/rescript-linter) |  |
| Roc |  |  |
| RST | [rstcheck](https://github.com/rstcheck/rstcheck), [restructuredtext-lint](https://github.com/twolfson/restructuredtext-lint) | [rstcheck](https://archlinux.org/packages/?name=rstcheck), [python-restructuredtext_lint](https://aur.archlinux.org/packages/python-restructuredtext_lint/) (AUR) |
| Ruby | [rubocop](https://rubocop.org/) | [rubocop](https://archlinux.org/packages/?name=rubocop) |
| Rust | [rust-clippy](https://github.com/rust-lang/rust-clippy) | [rust](https://archlinux.org/packages/?name=rust) |
| Scala | [scalafix](https://scalacenter.github.io/scalafix/) |  |
| Solidity | [solhint](https://github.com/protofire/solhint) |  |
| SQL | [sqlfluff](https://github.com/sqlfluff/sqlfluff) | [sqlfluff](https://archlinux.org/packages/?name=sqlfluff) |
| Standard ML |  |  |
| Svelte | [eslint-plugin-svelte](https://github.com/sveltejs/eslint-plugin-svelte) | [eslint](https://archlinux.org/packages/?name=eslint) |
| Swift | [SwiftLint](https://github.com/realm/SwiftLint) | [swiftlint](https://aur.archlinux.org/packages/swiftlint/) (AUR) |
| Systemd | [systemdlint](https://github.com/priv-kweihmann/systemdlint) | [systemdlint](https://aur.archlinux.org/packages/systemdlint/) (AUR) |
| SystemVerilog | [svlint](https://github.com/dalance/svlint) | [svlint](https://aur.archlinux.org/packages/svlint/) (AUR) |
| Tcl | [tclint](https://github.com/nmoroze/tclint) |  |
| Terraform | [tflint](https://github.com/terraform-linters/tflint), [tfsec](https://github.com/aquasecurity/tfsec) | [tflint](https://archlinux.org/packages/?name=tflint), [tfsec](https://aur.archlinux.org/packages/tfsec/) (AUR) |
| TOML | [taplo](https://github.com/tamasfe/taplo), [tombi](https://github.com/tombi-toml/tombi) | [taplo-cli](https://archlinux.org/packages/?name=taplo-cli), [tombi](https://archlinux.org/packages/?name=tombi) |
| (La)TeX | [texlive](https://tug.org/texlive/) | [texlive-binextra](https://archlinux.org/packages/?name=texlive-binextra) |
| TypeScript | [biome](https://biomejs.dev/), [oxlint](https://oxc.rs/#feature-linter), [deno lint](https://docs.deno.com/runtime/reference/cli/lint/) | [biome](https://archlinux.org/packages/?name=biome), [oxlint](https://aur.archlinux.org/packages/oxlint/) (AUR), [deno](https://archlinux.org/packages/?name=deno) |
| Typst |  |  |
| V |  |  |
| Vala | [vala-lint](https://github.com/vala-lang/vala-lint) | [vala-lint-git](https://aur.archlinux.org/packages/vala-lint-git/) (AUR) |
| Vimscript | [Vint](https://github.com/Vimjas/vint) | [vint](https://archlinux.org/packages/?name=vint) |
| Vue | [eslint](https://eslint.vuejs.org/) | [eslint-plugin-vue](https://aur.archlinux.org/packages/eslint-plugin-vue/) (AUR) |
| WebAssembly |  |  |
| XML | [tidy](https://www.html-tidy.org/) | [tidy](https://archlinux.org/packages/?name=tidy) |
| YAML | [yamllint](https://github.com/adrienverge/yamllint) | [yamllint](https://archlinux.org/packages/?name=yamllint) |
| Zig | [zlint](https://github.com/DonIsaac/zlint) | [zlint](https://aur.archlinux.org/packages/zlint/) (AUR) |
| Zsh |  |  |

## See also

- [Comprehensive list of linters](https://github.com/caramelomartins/awesome-linters)

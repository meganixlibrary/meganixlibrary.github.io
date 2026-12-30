---
title: "Language Server Protocol"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Language_Server_Protocol"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 888797
updated: "2026-10-26"
---

# Language Server Protocol

**Related articles**

- [Lint](Lint.md)
- [Formatter](Formatter.md)
- [Debug adapter protocol](Debug_adapter_protocol.md)

[Language Server Protocol (LSP)](https://microsoft.github.io/language-server-protocol/) defines the protocol used between an editor or IDE and a language server that provides language features like auto complete, go to definition, find all references.

Language servers can be installed natively using the following packages. If your programming language is not in the list, search in the Arch [official repositories](https://wiki.archlinux.org/title/Official_repositories) or in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

> **Note:** In most cases, you only need one Language Server for each language. However, some Language Severs do not provide certain features, in which case you may want to install multiple Language Servers for a single language. Consult the upstream documentation for more information.

| Language | Language Server | Language server package |
|---|---|---|
| Ada/SPARK | [als](https://github.com/AdaCore/ada_language_server) | [ada_language_server](https://aur.archlinux.org/packages/ada_language_server/) (AUR) |
| Angular | [angularls](https://github.com/angular/angular/tree/main/vscode-ng-language-service) |  |
| Ansible | [ansible-language-server](https://ansible.readthedocs.io/projects/vscode-ansible/als/) | [ansible-language-server](https://aur.archlinux.org/packages/ansible-language-server/) (AUR) |
| Arduino | [arduino-language-server](https://github.com/arduino/arduino-language-server) | [arduino-language-server](https://archlinux.org/packages/?name=arduino-language-server) |
| Assembly | [asm-lsp](https://github.com/bergercookie/asm-lsp) | [asm-lsp](https://aur.archlinux.org/packages/asm-lsp/) (AUR) |
| Astrojs | [astrojs-language-server](https://github.com/withastro/language-tools) | [astrojs-language-server](https://aur.archlinux.org/packages/astrojs-language-server/) (AUR) |
| Autotools | [autotools-language-server](https://github.com/Freed-Wu/autotools-language-server) | [autotools-language-server](https://aur.archlinux.org/packages/autotools-language-server/) (AUR) |
| AWK | [awk-language-server](https://github.com/Beaglefoot/awk-language-server) | [awk-language-server](https://aur.archlinux.org/packages/awk-language-server/) (AUR) |
| Bash | [bashls](https://github.com/bash-lsp/bash-language-server) | [bash-language-server](https://archlinux.org/packages/?name=bash-language-server) |
| Bazel | [bazelrc-lsp](https://github.com/salesforce-misc/bazelrc-lsp) | [bazelrc-lsp](https://aur.archlinux.org/packages/bazelrc-lsp/) (AUR) |
| Bicep | [bicep](https://github.com/Azure/bicep) | [bicep-langserver-bin](https://aur.archlinux.org/packages/bicep-langserver-bin/) (AUR) |
| C3 | [c3-lsp](https://github.com/pherrymason/c3-lsp) | [c3-lsp](https://aur.archlinux.org/packages/c3-lsp/) (AUR) |
| C# | [omnisharp-roslyn](https://github.com/OmniSharp/omnisharp-roslyn) | [omnisharp-roslyn](https://aur.archlinux.org/packages/omnisharp-roslyn/) (AUR) |
| C, C++, Objective-C | [ccls](https://github.com/MaskRay/ccls), [clangd](https://clangd.llvm.org/) | [ccls](https://archlinux.org/packages/?name=ccls), [clang](https://archlinux.org/packages/?name=clang) |
| Cabal | [hls](https://github.com/haskell/haskell-language-server) | [haskell-language-server](https://archlinux.org/packages/?name=haskell-language-server) |
| Clojure | [clojure_lsp](https://clojure-lsp.io/) | [clojure-lsp-bin](https://aur.archlinux.org/packages/clojure-lsp-bin/) (AUR) |
| CMake | [cmake](https://github.com/regen100/cmake-language-server), [neocmakelsp](https://neocmakelsp.github.io/) | [cmake-language-server](https://aur.archlinux.org/packages/cmake-language-server/) (AUR), [neocmakelsp](https://aur.archlinux.org/packages/neocmakelsp/) (AUR) |
| CodeQL | [codeqlls](https://github.com/github/codeql-cli-binaries) | [codeql](https://aur.archlinux.org/packages/codeql/) (AUR) |
| Crystal | [crystalline](https://github.com/elbywan/crystalline/) | [crystalline](https://aur.archlinux.org/packages/crystalline/) (AUR) |
| CSS, LESS, SASS | [cssls](https://github.com/microsoft/vscode), [tailwindcss](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/main/packages/tailwindcss-language-server) | [vscode-css-languageserver](https://archlinux.org/packages/?name=vscode-css-languageserver), [tailwindcss-language-server](https://archlinux.org/packages/?name=tailwindcss-language-server) |
| D | [serve-d](https://github.com/Pure-D/serve-d) | [serve-d](https://aur.archlinux.org/packages/serve-d/) (AUR) |
| Dart | [dartls](https://github.com/dart-lang/sdk/tree/main/pkg/analysis_server/tool/lsp_spec) | [dart](https://archlinux.org/packages/?name=dart) |
| Dhall | [dhall-lang](https://github.com/dhall-lang/dhall-haskell/tree/main/dhall-lsp-server#readme) | [dhall-lsp-server](https://archlinux.org/packages/?name=dhall-lsp-server) |
| Dockerfile, Dockercompose | [dockerls](https://github.com/rcjsuen/dockerfile-language-server), [compose-language-service](https://github.com/microsoft/compose-language-service) | [dockerfile-language-server](https://archlinux.org/packages/?name=dockerfile-language-server), [nodejs-compose-language-service](https://aur.archlinux.org/packages/nodejs-compose-language-service/) (AUR) |
| DOT | [dot-language-server](https://github.com/nikeee/dot-language-server) | [dot-language-server](https://archlinux.org/packages/?name=dot-language-server) |
| Elixir | [elixirls](https://elixir-lsp.github.io/elixir-ls/) | [elixir-ls](https://aur.archlinux.org/packages/elixir-ls/) (AUR) |
| Elm | [elmls](https://github.com/elm-tooling/elm-language-server) | [elm-language-server](https://aur.archlinux.org/packages/elm-language-server/) (AUR) |
| Erlang | [elp](https://whatsapp.github.io/erlang-language-platform/), [erlangls](https://erlang-ls.github.io) | [elp](https://aur.archlinux.org/packages/elp/) (AUR), [erlang_ls](https://aur.archlinux.org/packages/erlang_ls/) (AUR) |
| F# | [fsautocomplete](https://github.com/ionide/FsAutoComplete), [fsharp-language-server](https://github.com/fsprojects/fsharp-language-server) | [fsharp-language-server](https://aur.archlinux.org/packages/fsharp-language-server/) (AUR), [fsautocomplete-bin](https://aur.archlinux.org/packages/fsautocomplete-bin/) (AUR) |
| Fennel | [fennel-ls](https://git.sr.ht/~xerool/fennel-ls) | [fennel-ls](https://aur.archlinux.org/packages/fennel-ls/) (AUR) |
| Fish | [fish-lsp](https://github.com/ndonfris/fish-lsp) | [fish-lsp](https://aur.archlinux.org/packages/fish-lsp/) (AUR) |
| Flow | [flow](https://flow.org/) | [flow](https://aur.archlinux.org/packages/flow/) (AUR) |
| Fortran | [fortls](https://fortls.fortran-lang.org/), [fortran-language-server](https://github.com/hansec/fortran-language-server) | [fortls](https://aur.archlinux.org/packages/fortls/) (AUR), [fortran-language-server](https://aur.archlinux.org/packages/fortran-language-server/) (AUR) |
| GDScript | [gdscript](https://godotengine.org/) | [godot](https://archlinux.org/packages/?name=godot) |
| General purpose | [diagnosticls](https://github.com/iamcco/diagnostic-languageserver), [efm](https://github.com/mattn/efm-langserver) | [diagnostic-languageserver](https://aur.archlinux.org/packages/diagnostic-languageserver/) (AUR), [efm-langserver](https://aur.archlinux.org/packages/efm-langserver/) (AUR) |
| Gleam | [gleam](https://gleam.run/language-server) | [gleam](https://archlinux.org/packages/?name=gleam) |
| GOlang | [gopls](https://github.com/golang/tools/tree/master/gopls) | [gopls](https://archlinux.org/packages/?name=gopls) |
| GraphQL | [graphql](https://github.com/graphql/graphiql) | [graphql-lsp](https://aur.archlinux.org/packages/graphql-lsp/) (AUR) |
| Groovy | [groovyls](https://github.com/GroovyLanguageServer/groovy-language-server) | [groovy-language-server-git](https://aur.archlinux.org/packages/groovy-language-server-git/) (AUR) |
| Haskell | [hls](https://github.com/haskell/haskell-language-server) | [haskell-language-server](https://archlinux.org/packages/?name=haskell-language-server) |
| Haxe | [haxe_language_server](https://github.com/vshaxe/haxe-language-server) |  |
| HTML | [html](https://github.com/microsoft/vscode) | [vscode-html-languageserver](https://archlinux.org/packages/?name=vscode-html-languageserver) |
| Hyprlang | [hyprls](https://github.com/hyprland-community/hyprls) | [hyprls](https://aur.archlinux.org/packages/hyprls/) (AUR) |
| Janet | [janet-lsp](https://github.com/CFiggers/janet-lsp) |  |
| Java | [java_language_server](https://github.com/georgewfraser/java-language-server), [jdtls](https://github.com/eclipse-jdtls/eclipse.jdt.ls) | [java-language-server](https://aur.archlinux.org/packages/java-language-server/) (AUR), [jdtls](https://aur.archlinux.org/packages/jdtls/) (AUR) |
| JavaScript | [denols](https://deno.com/) | [deno](https://archlinux.org/packages/?name=deno) |
| JSON | [jsonls](https://github.com/microsoft/vscode) | [vscode-json-languageserver](https://archlinux.org/packages/?name=vscode-json-languageserver) |
| Julia | [julials](https://github.com/julia-vscode/julia-vscode) |  |
| Jupyter | [jupyterlab-lsp](https://github.com/jupyter-lsp/jupyterlab-lsp) | [jupyterlab-lsp](https://archlinux.org/packages/?name=jupyterlab-lsp) |
| Just | [just-lsp](https://github.com/terror/just-lsp) | [just-lsp](https://archlinux.org/packages/?name=just-lsp) |
| KDL |  |  |
| Kotlin | [kotlin_language_server](https://github.com/fwcd/kotlin-language-server) | [kotlin-language-server](https://aur.archlinux.org/packages/kotlin-language-server/) (AUR) |
| Kubernetes |  |  |
| Lean 3 | [lean3ls](https://github.com/leanprover/lean-client-js) | [lean-language-server](https://aur.archlinux.org/packages/lean-language-server/) (AUR) |
| Lean 4 |  |  |
| Lua | [lua_ls](https://luals.github.io/), [emmylua_ls](https://github.com/EmmyLuaLs/emmylua-analyzer-rust) | [lua-language-server](https://archlinux.org/packages/?name=lua-language-server), [emmylua-ls-bin](https://aur.archlinux.org/packages/emmylua-ls-bin/) (AUR) |
| Makefile | [autotools-language-server](https://github.com/Freed-Wu/autotools-language-server) | [autotools-language-server](https://aur.archlinux.org/packages/autotools-language-server/) (AUR) |
| Markdown | [marksman](https://github.com/artempyanykh/marksman), [markdown-oxide](https://github.com/Feel-ix-343/markdown-oxide), [rumdl](https://github.com/rvben/rumdl), [sanemark](https://github.com/nkitsaini/sanemark) | [marksman](https://archlinux.org/packages/?name=marksman), [markdown-oxide](https://archlinux.org/packages/?name=markdown-oxide), [rumdl](https://archlinux.org/packages/?name=rumdl) |
| Meson | [muon analyze lsp](https://docs.muon.build/features.html#muon-analyze), [mesonlsp](https://github.com/JCWasmx86/MesonLSP) | [muon-meson](https://aur.archlinux.org/packages/muon-meson/) (AUR), [mesonlsp](https://aur.archlinux.org/packages/mesonlsp/) (AUR) |
| Mojo | [mojo-lsp-server](https://github.com/modular/modular) | [mojo-git](https://aur.archlinux.org/packages/mojo-git/) (AUR) |
| Natural language | [typos-lsp](https://github.com/tekumara/typos-lsp), [codebook](https://github.com/blopker/codebook) | [typos-lsp](https://archlinux.org/packages/?name=typos-lsp), [codebook-lsp](https://archlinux.org/packages/?name=codebook-lsp) |
| Nginx | [nginx-language-server](https://github.com/pappasam/nginx-language-server) |  |
| Nickel | [nls](https://nickel-lang.org/) | [nickel-language-server](https://archlinux.org/packages/?name=nickel-language-server) |
| Nim | [nimls](https://github.com/PMunch/nimlsp) | [nimlsp](https://aur.archlinux.org/packages/nimlsp/) (AUR) |
| nix | [nil](https://github.com/oxalica/nil), [nixd](https://github.com/nix-community/nixd) | [nil-git](https://aur.archlinux.org/packages/nil-git/) (AUR), [nixd](https://aur.archlinux.org/packages/nixd/) (AUR) |
| Nushell | [nu --lsp](https://www.nushell.sh/) | [nushell](https://archlinux.org/packages/?name=nushell) |
| OCaml, Reason | [ocamllsp](https://github.com/ocaml/ocaml-lsp) | [ocaml-lsp-git](https://aur.archlinux.org/packages/ocaml-lsp-git/) (AUR) |
| Odin | [ols](https://github.com/DanielGavin/ols) | [ols](https://archlinux.org/packages/?name=ols) |
| OmniSharp | [omnisharp](https://github.com/OmniSharp/omnisharp-roslyn) | [omnisharp-roslyn](https://aur.archlinux.org/packages/omnisharp-roslyn/) (AUR) |
| Perl | [perlls](https://metacpan.org/dist/Perl-LanguageServer) | [perl-perl-languageserver](https://aur.archlinux.org/packages/perl-perl-languageserver/) (AUR) |
| PHP | [phpactor](https://github.com/phpactor/phpactor), [intelephense](https://intelephense.com/) | [phpactor](https://aur.archlinux.org/packages/phpactor/) (AUR), [nodejs-intelephense](https://aur.archlinux.org/packages/nodejs-intelephense/) (AUR) |
| Pkl | [pkl-lsp](https://github.com/apple/pkl-lsp) |  |
| Pony | [pony-lsp](https://github.com/ponylang/ponyc/tree/main/tools/pony-lsp) | [ponyc](https://archlinux.org/packages/?name=ponyc) |
| PowerShell | [powershell_es](https://github.com/PowerShell/PowerShellEditorServices) | [powershell-editor-services-bin](https://aur.archlinux.org/packages/powershell-editor-services-bin/) (AUR) |
| PureScript | [purescriptls](https://github.com/nwolverson/purescript-language-server) | [purescript-language-server](https://aur.archlinux.org/packages/purescript-language-server/) (AUR) |
| Python | [pylsp](https://github.com/python-lsp/python-lsp-server), [basedpyright](https://docs.basedpyright.com), [pyright](https://microsoft.github.io/pyright), [jedi_language_server](https://github.com/pappasam/jedi-language-server), [pyrefly](https://pyrefly.org/), [ruff](https://docs.astral.sh/ruff/), [ty](https://docs.astral.sh/ty/) | [python-lsp-server](https://archlinux.org/packages/?name=python-lsp-server), [pyright](https://archlinux.org/packages/?name=pyright), [basedpyright](https://aur.archlinux.org/packages/basedpyright/) (AUR), [jedi-language-server](https://archlinux.org/packages/?name=jedi-language-server), [pyrefly](https://aur.archlinux.org/packages/pyrefly/) (AUR), [ruff](https://archlinux.org/packages/?name=ruff), [ty](https://archlinux.org/packages/?name=ty) |
| QML | [qmlls](https://doc.qt.io/qt-6/qtqml-tooling-qmlls.html) | [qt6-declarative](https://archlinux.org/packages/?name=qt6-declarative) |
| R | [r_language_server](https://cran.r-project.org/web/packages/languageserver/index.html) | [r-languageserver](https://aur.archlinux.org/packages/r-languageserver/) (AUR) |
| Racket | [racket_langserver](https://github.com/jeapostrophe/racket-langserver) |  |
| ReScript | [rescriptls](https://github.com/rescript-lang/rescript-vscode) | [rescript-ls](https://aur.archlinux.org/packages/rescript-ls/) (AUR) |
| Roc | [roc_language_server](https://github.com/roc-lang/roc/tree/main/crates/language_server#roc_language_server) | [roc-nightly-bin](https://aur.archlinux.org/packages/roc-nightly-bin/) (AUR) |
| RST |  |  |
| Ruby | [solargraph](https://solargraph.org/), [sorbet](https://sorbet.org/), [ruby-lsp](https://github.com/Shopify/ruby-lsp) | [ruby-solargraph](https://aur.archlinux.org/packages/ruby-solargraph/) (AUR), [ruby-sorbet-runtime](https://archlinux.org/packages/?name=ruby-sorbet-runtime), [ruby-lsp](https://archlinux.org/packages/?name=ruby-lsp) |
| Rust | [rust_analyzer](https://rust-analyzer.github.io/) | [rust-analyzer](https://archlinux.org/packages/?name=rust-analyzer) |
| Scala | [metals](https://scalameta.org/metals/) | [metals](https://aur.archlinux.org/packages/metals/) (AUR) |
| Solidity | [solc --lsp](https://www.soliditylang.org/) | [solidity](https://aur.archlinux.org/packages/solidity/) (AUR) |
| SQL | [sqls](https://github.com/sqls-server/sqls), [sql-language-server](https://github.com/joe-re/sql-language-server) | [sqls](https://aur.archlinux.org/packages/sqls/) (AUR), [sql-language-server](https://aur.archlinux.org/packages/sql-language-server/) (AUR) |
| Standard ML | [Millet](https://github.com/azdavis/millet) | [millet](https://aur.archlinux.org/packages/millet/) (AUR) |
| Svelte | [svelte](https://github.com/sveltejs/language-tools/tree/master/packages/language-server) | [svelte-language-server](https://archlinux.org/packages/?name=svelte-language-server) |
| Swift | [sourcekit](https://github.com/swiftlang/sourcekit-lsp) | [swift-language](https://aur.archlinux.org/packages/swift-language/) (AUR) |
| Systemd | [systemd-lsp](https://github.com/JFryy/systemd-lsp) | [systemd-lsp](https://archlinux.org/packages/?name=systemd-lsp) |
| SystemVerilog | [svls](https://github.com/dalance/svls) | [svls](https://aur.archlinux.org/packages/svls/) (AUR) |
| Tcl |  |  |
| Terraform | [terraformls](https://github.com/hashicorp/terraform-ls) | [terraform-ls](https://aur.archlinux.org/packages/terraform-ls/) (AUR) |
| TOML | [taplo](https://github.com/tamasfe/taplo), [tombi](https://github.com/tombi-toml/tombi) | [taplo-cli](https://archlinux.org/packages/?name=taplo-cli), [tombi](https://archlinux.org/packages/?name=tombi) |
| (La)TeX | [texlab](https://github.com/latex-lsp/texlab/) | [texlab](https://archlinux.org/packages/?name=texlab) |
| TypeScript | [tsserver](https://github.com/typescript-language-server/typescript-language-server), [denols](https://deno.com/) | [typescript-language-server](https://archlinux.org/packages/?name=typescript-language-server), [deno](https://archlinux.org/packages/?name=deno) |
| Typst | [tinymist](https://github.com/Myriad-Dreamin/tinymist) | [tinymist](https://archlinux.org/packages/?name=tinymist) |
| V | [v-analyzer](https://github.com/vlang/v-analyzer) | [v-analyzer-bin](https://aur.archlinux.org/packages/v-analyzer-bin/) (AUR) |
| Vala | [vala_ls](https://github.com/vala-lang/vala-language-server) | [vala-language-server](https://aur.archlinux.org/packages/vala-language-server/) (AUR) |
| Vimscript | [vimls](https://github.com/iamcco/vim-language-server) | [vim-language-server](https://aur.archlinux.org/packages/vim-language-server/) (AUR) |
| Vue | [volar](https://github.com/vuejs/language-tools) | [vue-language-server](https://archlinux.org/packages/?name=vue-language-server) |
| WebAssembly | [wasm-language-tools](https://wasm-language-tools.netlify.app/) | [wasm-language-tools](https://aur.archlinux.org/packages/wasm-language-tools/) (AUR) |
| XML | [LemMinX](https://github.com/eclipse-lemminx/lemminx) | [lemminx](https://aur.archlinux.org/packages/lemminx/) (AUR) |
| YAML | [yamlls](https://github.com/redhat-developer/yaml-language-server) | [yaml-language-server](https://archlinux.org/packages/?name=yaml-language-server) |
| Zig | [zls](https://zigtools.org/zls/) | [zls](https://archlinux.org/packages/?name=zls) |
| Zsh |  |  |

## See also

- [Wikipedia:Language Server Protocol](https://en.wikipedia.org/wiki/Language_Server_Protocol)
- [Comprehensive list of LSP configs for neovim](https://github.com/neovim/nvim-lspconfig/blob/master/doc/configs.md)
- [langserver](https://langserver.org/) A community-driven source of knowledge for Language Server Protocol implementations

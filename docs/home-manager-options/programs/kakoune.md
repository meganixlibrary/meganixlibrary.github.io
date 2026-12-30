---
title: "programs.kakoune"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/kakoune.html"
license: "MIT"
options: 55
---

# programs.kakoune

## `programs.kakoune.enable`

Whether to enable the kakoune text editor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.package`

The kakoune-unwrapped package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.kakoune-unwrapped
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.colorSchemePackage`

A kakoune color schemes to add to your colors folder. This works because kakoune recursively checks `$XDG_CONFIG_HOME/kak/colors/`. To apply the color scheme use `programs.kakoune.config.colorScheme = "theme"`.

**Type:** `null or package`

**Default:**

```nix
null
```

**Example:**

```nix
pkgs.kakounePlugins.kakoune-catppuccin
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config`

kakoune configuration options.

**Type:** `null or (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.alignWithTabs`

Use tabs for the align command.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.autoComplete`

Modes in which to display possible completions. The kakoune default is `[ "insert" "prompt" ]`.

**Type:** `null or (list of (one of "insert", "prompt"))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.autoInfo`

Contexts in which to display automatic information box. The kakoune default is `[ "command" "onkey" ]`.

**Type:** `null or (list of (one of "command", "onkey", "normal"))`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "command"
  "normal"
]
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.autoReload`

Reload buffers when an external modification is detected. The kakoune default is `"ask"`.

**Type:** `null or one of "yes", "no", "ask"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.colorScheme`

Set the color scheme. To see available schemes, enter `colorscheme` at the kakoune prompt.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.hooks`

Global hooks. For documentation, see <https://github.com/mawww/kakoune/blob/master/doc/pages/hooks.asciidoc>.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.hooks.*.commands`

Commands to run when the hook is activated.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"set-option window indentwidth 2"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.hooks.*.group`

Add the hook to the named group.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.hooks.*.name`

The name of the hook. For a description, see <https://github.com/mawww/kakoune/blob/master/doc/pages/hooks.asciidoc#default-hooks>.

**Type:** `one of "NormalIdle", "NormalKey", "InsertIdle", "InsertKey", "InsertChar", "InsertDelete", "InsertMove", "WinCreate", "WinClose", "WinResize", "WinDisplay", "WinSetOption", "BufSetOption", "BufNewFile", "BufOpenFile", "BufCreate", "BufWritePre", "BufWritePost", "BufReload", "BufClose", "BufOpenFifo", "BufReadFifo", "BufCloseFifo", "RuntimeError", "ModeChange", "PromptIdle", "GlobalSetOption", "KakBegin", "KakEnd", "FocusIn", "FocusOut", "RawKey", "InsertCompletionShow", "InsertCompletionHide", "ModuleLoaded", "ClientCreate", "ClientClose", "RegisterModified", "User"`

**Example:**

```nix
"SetOption"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.hooks.*.once`

Remove the hook after running it once.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.hooks.*.option`

Additional option to pass to the hook.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"filetype=latex"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.incrementalSearch`

Execute a search as it is being typed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.indentWidth`

The width of an indentation in spaces. The kakoune default is `4`. If `0`, a tab will be used instead.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.keyMappings`

User-defined key mappings. For documentation, see <https://github.com/mawww/kakoune/blob/master/doc/pages/mapping.asciidoc>.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.keyMappings.*.docstring`

Optional documentation text to display in info boxes.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.keyMappings.*.effect`

The sequence of keys to be mapped.

**Type:** `string`

**Example:**

```nix
":wq<ret>"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.keyMappings.*.key`

The key to be mapped. See <https://github.com/mawww/kakoune/blob/master/doc/pages/mapping.asciidoc#mappable-keys> for possible values.

**Type:** `string`

**Example:**

```nix
"<a-x>"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.keyMappings.*.mode`

The mode in which the mapping takes effect.

**Type:** `string`

**Example:**

```nix
"user"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.numberLines`

Settings for the number lines highlighter.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.numberLines.enable`

Whether to enable the number lines highlighter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.numberLines.highlightCursor`

Highlight the cursor line with a separate face.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.numberLines.relative`

Show line numbers relative to the main cursor line.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.numberLines.separator`

String that separates the line number column from the buffer contents. The kakoune default is `"|"`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.scrollOff`

How many lines and columns to keep visible around the cursor.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.scrollOff.columns`

The number of columns to keep visible around the cursor.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.scrollOff.lines`

The number of lines to keep visible around the cursor.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
0
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showMatching`

Highlight the matching char of the character under the selections' cursor using the `MatchingChar` face.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showWhitespace`

Settings for the show whitespaces highlighter.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showWhitespace.enable`

Whether to enable the show whitespace highlighter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showWhitespace.lineFeed`

The character to display for line feeds. The kakoune default is `"¬"`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showWhitespace.nonBreakingSpace`

The character to display for non-breaking spaces. The kakoune default is `"⍽"`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showWhitespace.space`

The character to display for spaces. The kakoune default is `"·"`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showWhitespace.tab`

The character to display for tabs. The kakoune default is `"→"`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.showWhitespace.tabStop`

The character to append to tabs to reach the width of a tabstop. The kakoune default is `" "`.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.tabStop`

The width of a tab in spaces. The kakoune default is `6`.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.ui`

Settings for the ncurses interface.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.ui.enableMouse`

Whether to enable mouse support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.ui.assistant`

The assistant displayed in info boxes.

**Type:** `one of "clippy", "cat", "dilbert", "none"`

**Default:**

```nix
"clippy"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.ui.setTitle`

Change the title of the terminal emulator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.ui.shiftFunctionKeys`

Amount by which shifted function keys are offset. That is, if the terminal sends F13 for Shift-F1, this should be `12`.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.ui.statusLine`

Where to display the status line.

**Type:** `one of "top", "bottom"`

**Default:**

```nix
"bottom"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.wrapLines`

Settings for the wrap lines highlighter.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.wrapLines.enable`

Whether to enable the wrap lines highlighter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.wrapLines.indent`

Preserve line indentation when wrapping.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.wrapLines.marker`

Prefix wrapped lines with marker text. If not `null`, the marker text will be displayed in the indentation if possible.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"⏎"
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.wrapLines.maxWidth`

Wrap text at maxWidth, even if the window is wider.

**Type:** `null or (unsigned integer, meaning >=0)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.config.wrapLines.word`

Wrap at word boundaries instead of codepoint boundaries.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.defaultEditor`

Whether to configure `kak` as the default editor using the `EDITOR` and `VISUAL` environment variables.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.extraConfig`

Extra configuration lines to add to `$XDG_CONFIG_HOME/kak/kakrc`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.finalPackage`

Resulting customized kakoune package.

**Type:** `null or package` (read only)

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

## `programs.kakoune.plugins`

List of kakoune plugins to install. To get a list of supported plugins run: `nix-env -f '<nixpkgs>' -qaP -A kakounePlugins`.

Requires `package` to not be set to have effect.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.kakounePlugins.fzf-kak ]
```

**Declared in:** [home-manager/modules/programs/kakoune.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/kakoune.nix)

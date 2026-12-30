---
title: "programs.termite"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/termite.html"
license: "MIT"
options: 42
---

# programs.termite

## `programs.termite.enable`

Whether to enable Termite VTE-based terminal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.enableVteIntegration`

Whether to enable Shell VTE integration.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.package`

The termite package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.termite
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.allowBold`

Allow the output of bold characters when the bold escape sequence appears.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.audibleBell`

Have the terminal beep on the terminal bell.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.backgroundColor`

Background color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"rgba(63, 63, 63, 0.8)"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.browser`

Set the default browser for opening links. If its not set, \$BROWSER is read. If that's not set, url hints will be disabled.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"\${pkgs.xdg-utils}/xdg-open"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.clickableUrl`

Auto-detected URLs can be clicked on to open them in your browser. Only enabled if a browser is configured or detected.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.colorsExtra`

Extra colors options that should be added to \[colors\] section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  color0 = #3f3f3f
  color1 = #705050
  color2 = #60b48a
''
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.cursorBlink`

Specify the how the terminal's cursor should behave. Accepts system to respect the gtk global configuration, on and off to explicitly enable or disable them.

**Type:** `null or one of "system", "on", "off"`

**Default:**

```nix
null
```

**Example:**

```nix
"system"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.cursorColor`

Cursor color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#dcdccc"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.cursorForegroundColor`

Cursor foreground color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#dcdccc"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.cursorShape`

Specify how the cursor should look. Accepts block, ibeam and underline.

**Type:** `null or one of "block", "underline", "ibeam"`

**Default:**

```nix
null
```

**Example:**

```nix
"block"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.dynamicTitle`

Settings dynamic title allows the terminal and the shell to update the terminal's title.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.filterUnmatchedUrls`

Whether to hide url hints not matching input in url hints mode.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.font`

The font description for the terminal's font.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Monospace 12"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.foregroundBoldColor`

Foreground bold color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#ffffff"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.foregroundColor`

Foreground color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#dcdccc"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.fullscreen`

Enables entering fullscreen mode by pressing F11.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.geometry`

The default window geometry for new terminal windows.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"640x480"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.highlightColor`

highlight color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#2f2f2f"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsActiveBackgroundColor`

Hints active background color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#3f3f3f"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsActiveForegroundColor`

Hints active foreground color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#e68080"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsBackgroundColor`

Hints background color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#3f3f3f"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsBorderColor`

Hints border color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#3f3f3f"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsBorderWidth`

Hints border width.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0.5"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsExtra`

Extra hints options that should be added to \[hints\] section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"border = #3f3f3f"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsFont`

The font description for the hints font.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"Monospace 12"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsForegroundColor`

Hints foreground color value.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"#dcdccc"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsPadding`

Hints padding.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
2
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.hintsRoundness`

Hints roundness.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0.2"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.iconName`

The name of the icon to be used for the terminal process.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"terminal"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.modifyOtherKeys`

Emit escape sequences for extra keys, like the modifyOtherKeys resource for `xterm(1)`.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.mouseAutohide`

Automatically hide the mouse pointer when you start typing.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.optionsExtra`

Extra options that should be added to \[options\] section.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"fullscreen = true"
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.scrollOnKeystroke`

Scroll to the bottom automatically when a key is pressed.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.scrollOnOutput`

Scroll to the bottom when the shell generates output.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.scrollbackLines`

Set the number of lines to limit the terminal's scrollback.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Example:**

```nix
10000
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.scrollbar`

Scrollbar position.

**Type:** `null or one of "off", "left", "right"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.searchWrap`

Search from top again when you hit the bottom.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.sizeHints`

Enable size hints. Locks the terminal resizing to increments of the terminal's cell size. Requires a window manager that respects scroll hints.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

## `programs.termite.urgentOnBell`

Sets the window as urgent on the terminal bell.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/termite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/termite.nix)

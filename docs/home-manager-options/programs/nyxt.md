---
title: "programs.nyxt"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/nyxt.html"
license: "MIT"
options: 3
---

# programs.nyxt

## `programs.nyxt.enable`

Whether to enable Nyxt.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/nyxt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nyxt.nix)

## `programs.nyxt.package`

The nyxt package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.nyxt
```

**Declared in:** [home-manager/modules/programs/nyxt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nyxt.nix)

## `programs.nyxt.config`

Configuration file for Nyxt, written in the Common Lisp programming language.

**Type:** `strings concatenated with "\n" or absolute path`

**Default:**

```nix
""
```

**Example:**

```nix
''
  (in-package #:nyxt-user)
  
  (defvar *my-search-engines*
    (list
     (make-instance 'search-engine
                    :name "Google"
                    :shortcut "goo"
                    #+nyxt-4 :control-url #+nyxt-3 :search-url
                    "https://duckduckgo.com/?q=~a")
     (make-instance 'search-engine
                    :name "MDN"
                    :shortcut "mdn"
                    #+nyxt-4 :control-url #+nyxt-3 :search-url
                    "https://developer.mozilla.org/en-US/search?q=~a")))
  
  (define-configuration browser
    ((restore-session-on-startup-p nil)
     (default-new-buffer-url (quri:uri "https://github.com/atlas-engineer/nyxt"))
     (external-editor-program (if (member :flatpak *features*)
                                  "flatpak-spawn --host emacsclient -r"
                                  "emacsclient -r"))
     #+nyxt-4
     (search-engine-suggestions-p nil)
     #+nyxt-4
     (search-engines (append %slot-default% *my-search-engines*))
     ;; Sets the font for the Nyxt UI (not for webpages).
     (theme (make-instance 'theme:theme
                           :font-family "Iosevka"
                           :monospace-font-family "Iosevka"))
     ;; Whether code sent to the socket gets executed.  You must understand the
     ;; risks before enabling this: a privileged user with access to your system
     ;; can then take control of the browser and execute arbitrary code under your
     ;; user profile.
     ;; (remote-execution-p t)
     ))
''
```

**Declared in:** [home-manager/modules/programs/nyxt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/nyxt.nix)

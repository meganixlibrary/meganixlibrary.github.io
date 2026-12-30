---
title: "news"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/news.html"
license: "MIT"
options: 1
---

# news

## `news.display`

How unread and relevant news should be presented when running `home-manager build` and `home-manager switch`.

The options are

- `silent`

  Do not print anything during build or switch. The `home-manager news` command still works for viewing the entries.

- `notify`

  The number of unread and relevant news entries will be printed to standard output. The `home-manager news` command can later be used to view the entries.

- `show`

  A pager showing unread news entries is opened.

**Type:** `one of "silent", "notify", "show"`

**Default:**

```nix
"notify"
```

**Declared in:** [home-manager/modules/misc/news](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/misc/news)

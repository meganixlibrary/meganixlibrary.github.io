---
title: "programs.newsboat"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/newsboat.html"
license: "MIT"
options: 17
---

# programs.newsboat

## `programs.newsboat.enable`

Whether to enable the Newsboat feed reader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.package`

The newsboat package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.newsboat
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.autoFetchArticles.enable`

Whether to enable automatic article fetcher timer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.autoFetchArticles.onCalendar`

How often to fetch new articles.

See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"daily"
```

**Example:**

```nix
"weekly"
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.autoReload`

Whether to enable automatic reloading while newsboat is running.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.autoVacuum.enable`

Whether to enable automatic cleaning of the newsboat cache.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.autoVacuum.onCalendar`

How often to run the cleaning command.

See [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) for more information about the format.

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Example:**

```nix
"monthly"
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.browser`

External browser to use.

**Type:** `string`

**Default:**

```nix
${pkgs.xdg-utils}/bin/xdg-open
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.extraConfig`

Extra configuration values that will be appended to the end.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.maxItems`

Maximum number of items per feed, 0 for infinite.

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.queries`

A list of queries to use.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  foo = "rssurl =~ \"example.com\"";
}
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.reloadThreads`

How many threads to use for updating the feeds.

**Type:** `signed integer`

**Default:**

```nix
5
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.reloadTime`

Time in minutes between reloads.

**Type:** `null or signed integer`

**Default:**

```nix
60
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.urls`

List of news feeds. Leave it empty if you want to manage feeds imperatively, for example, using Syncthing.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    tags = [
      "foo"
      "bar"
    ];
    url = "http://example.com";
  }
]
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.urls.*.tags`

Feed tags.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "foo"
  "bar"
]
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.urls.*.title`

Feed title.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"ORF News"
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

## `programs.newsboat.urls.*.url`

Feed URL.

**Type:** `string`

**Example:**

```nix
"http://example.com"
```

**Declared in:** [home-manager/modules/programs/newsboat.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/newsboat.nix)

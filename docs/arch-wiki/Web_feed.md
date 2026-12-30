---
title: "Web feed"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Web_feed"
license: "GFDL-1.3-or-later"
aliases: ["RSS"]
categories: ["Web"]
revision: 853219
updated: "2025-11-17"
---

# Web feed

**Related articles**

- [List_of_applications/Internet#News,\_RSS,\_and_blogs](List_of_applications/Internet/news-rss-and-blogs.md)
- [Rss2email](Rss2email.md)

Certain websites provide [web feeds](https://en.wikipedia.org/wiki/Web_feed) or **news feeds** in [RSS](https://en.wikipedia.org/wiki/RSS), [Atom](https://en.wikipedia.org/wiki/Atom_%28Web_standard%29), or [JSON](https://en.wikipedia.org/wiki/JSON_Feed) format. [News aggregators](Category/News_aggregators.md) can check these feeds for updates allowing the user to subscribe to a blog or podcast.

## Obtaining web feeds

Even if a website does not advertise a web feed, it might still provide one. Try appending `/feed` or `/rss` to the URL. If that fails, open the website's source code by pressing `Ctrl+u` and then `Ctrl+f` to search for `<link rel="alternate" type="application/atom+xml"` or `<link rel="alternate" type="application/rss+xml"`. The Firefox addon [Awesome RSS](https://addons.mozilla.org/firefox/addon/awesome-rss/) adds a clickable icon to the address bar if a web feed is available.

If a website does not provide a feed, try [RSS-Bridge](https://github.com/rss-bridge/rss-bridge).

The following sections describe how to obtain feeds for certain websites.

### Arch Linux

- [News](https://archlinux.org/feeds/news/)
- [Overview page of all feeds](https://archlinux.org/feeds/)

### GitHub

Commits feeds use the following syntax:

```
https://github.com/user/repo/commits/branch/path/to/subdir.atom
```

### Reddit

Reddit provides [feeds](https://www.reddit.com/wiki/rss) for subreddits, posts and users: simply add `.rss` to the URL. If you have a Reddit account, you can find your personal feeds in [the preferences](https://www.reddit.com/prefs/feeds/).

### YouTube

Subscribe to a channel:

```
https://www.youtube.com/feeds/videos.xml?channel_id=UCxxxxxxxxxxxxxxxxxxxxxx
```

If the channel has a legacy URL ending in `/user/username`, you can also use:

```
https://www.youtube.com/feeds/videos.xml?user=username
```

You can download your subscriptions list from [Google Takeout](https://takeout.google.com/takeout/custom/youtube) and convert it to [OPML](https://en.wikipedia.org/wiki/OPML) using [\[1\]](https://github.com/jeb5/YouTube-Subscriptions-RSS).

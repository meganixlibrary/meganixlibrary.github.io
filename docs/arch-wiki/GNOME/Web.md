---
title: "GNOME/Web"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNOME/Web"
license: "GFDL-1.3-or-later"
aliases: ["Epiphany", "GNOME Web"]
categories: ["GNOME", "Web browser"]
revision: 834222
updated: "2025-05-20"
---

# GNOME/Web

Web is the default web browser for [GNOME](../GNOME.md). Web provides a simple and minimalist interface for accessing the internet. Whilst it is developed primarily for GNOME, Web works acceptably in other [desktop environments](../Desktop_environment.md) as well.

> **Note:** Web was known as [Epiphany](https://apps.gnome.org/Epiphany) prior to version 3.4. The application was given new descriptive names, one for each supported language. The name *Epiphany* is still used in numerous places such as the executable name, some package names, some desktop entries, and some GSettings schemas.

## Installation

Web can be [installed](../Help/Reading.md#installation-of-packages) with the [epiphany](https://archlinux.org/packages/?name=epiphany) package. If you want to save login passwords, install [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring).

## Configuration

### Blocking advertisements

Enabled by default, one can disable it by unchecking *Block Advertisements* in *Preferences*. EasyList is the default blocking list. All lists are periodically refreshed.

To get list of currently enabled filters:

```
$ gsettings get org.gnome.Epiphany content-filters
```

The filters can be modified using a JSON-formatted resource following examples at <https://gitlab.com/eyeo/filterlists/contentblockerlists>:

```
$ gsettings set org.gnome.Epiphany content-filters "['https://gitlab.com/eyeo/filterlists/contentblockerlists/-/raw/master/easylist_min_content_blocker.json', 'https://gitlab.com/eyeo/filterlists/contentblockerlists/-/raw/master/easylist+easylistchina-minified.json']"
```

> **Tip:** [dconf-editor](https://archlinux.org/packages/?name=dconf-editor) may be used as an GUI alternative.

### Tracking Prevention

Web includes *Intelligent Tracker Prevention*, which can be enabled in *Preferences*.

### Firefox Sync

Web allows the usage of [Firefox Sync](https://www.mozilla.org/en-US/firefox/sync/) to sync bookmarks, history, passwords and open tabs. It can be configured in the *Import and Export* dropdown menu.

### Web applications

Web can create web applications out of websites and add them to desktop menu. To configure and remove them enter `about:applications` in the address bar.

### Custom stylesheet

Web supports custom stylesheet you can enable under **Fonts and style** in **Preferences**.

Use example below to set new tab page layout and colors according to Adwaita dark variant:

`~/.config/epiphany/user-stylesheet.css`
```
#overview {
  background-color: #2E3436 !important;
  max-width: 100% !important;
  max-height: 100% !important;
  position: fixed !important;
}

#overview .overview-title {
  color: white !important;
}
```

### Fonts

Web does not check GNOME font settings, but checks [Font configuration](../Font_configuration.md).

### Video

See [GStreamer](../GStreamer.md) for required plugin installation.

To enable hardware accelerated video decoding, see [GStreamer#Hardware video acceleration](../GStreamer.md#hardware-video-acceleration) and [#Hardware accelerated compositing](Web.md#hardware-accelerated-compositing).

### Hardware accelerated compositing

By default hardware accelerated compositing is only used when required (on-demand) to display 3D transforms.

To force enable hardware accelerated compositing:

```
$ gsettings set org.gnome.Epiphany.web:/ hardware-acceleration-policy 'always'
```

### Proxy configuration

Web doesn't respect socks_proxy, instead, you can set http_proxy to a `socks:// URL` :

```
export http_proxy=socks://127.0.0.1:1080
```

More information: [Proxy server#Environment variables](../Proxy_server.md#environment-variables)

### Spell checking

By default, Web should work with your system language if the Spell Checking option is enabled in Preferences and relevant dictionaries are installed on your system. Additional languages have to be added to the Languages list in Web's preferences from a list of available ones. That list only shows languages for which the [Locale](../Locale.md) has been enabled on your system. The selection of languages in Preferences controls both spell checking and also the Accept-Language header.

## See also

- [Web - Apps for GNOME](https://apps.gnome.org/Epiphany)

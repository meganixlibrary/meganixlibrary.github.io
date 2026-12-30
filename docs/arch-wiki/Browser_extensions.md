---
title: "Browser extensions"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Browser_extensions"
license: "GFDL-1.3-or-later"
categories: ["Web browser", "Lists of software"]
revision: 884319
updated: "2026-09-03"
---

# Browser extensions

This article lists some [browser extensions](https://en.wikipedia.org/wiki/Browser_extension) available for [Firefox](Firefox.md) and/or [Chromium](Chromium.md).

## Installation

Firefox extensions can be installed from [addons.mozilla.org](https://addons.mozilla.org/firefox/) and managed at `about:addons`.

Chrome extensions can be installed from the [Chrome Web Store](https://chrome.google.com/webstore/category/extensions) and managed at `chrome://extensions/`.

Additionally, a few Firefox extensions can be found in the [official repositories](https://archlinux.org/groups/any/firefox-addons/) and some more in the [AUR](https://aur.archlinux.org/packages/?K=firefox-extension).

To simplify maintenance, this article does not link store pages or [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) packages of extensions. Readers are advised to obtain extensions through the linked official websites if no package is available.

> **Note:** Users should be aware that, in Chromium-based browsers, some extensions listed here aren't supported/functional anymore, after [the deprecation of Manifest v2](https://developer.chrome.com/docs/extensions/develop/migrate/mv2-deprecation-timeline). In such cases, you must either seek alternative extensions or switch to a different browser.

## Privacy

See also [Firefox/Privacy](Firefox/Privacy.md) and [Chromium/Tips and tricks#Security](Chromium.md#security).

> **Note:** It is not recommended to install all the privacy extensions. It can be counterproductive as they conflict with each other, and neither does it increase security whatsoever.

### Content blockers

> **Note:** Installing an adblocker is strongly recommended because of [Malvertising](https://en.wikipedia.org/wiki/Malvertising). Blocking ads will often also dramatically reduce website loading times.

- **[uBlock Origin](https://en.wikipedia.org/wiki/uBlock_Origin)** — A lightweight, efficient blocker which is easy on [memory and CPU](https://github.com/gorhill/uBlock#performance). It comes with several filter lists ready to use out-of-the-box (including EasyList, Peter Lowe's, several malware filter lists). Chromium and other Manifest V3 browsers need [uBlock Lite](https://github.com/uBlockOrigin/uBOL-home).
  <https://github.com/gorhill/uBlock/> || [firefox-ublock-origin](https://archlinux.org/packages/?name=firefox-ublock-origin)

- **[Adblock Plus](https://en.wikipedia.org/wiki/Adblock_Plus)** — Was a popular extension to block ads. Now that it is not blocking some ads on purpose [\[1\]](https://adblockplus.org/acceptable-ads), it may be a better idea to use a different blocker like uBlock Origin.
  <https://adblockplus.org/> || [firefox-adblock-plus](https://archlinux.org/packages/?name=firefox-adblock-plus), [Chromium](Chromium.md)

### Advanced control

- **uMatrix** — Now abandoned fork of HTTP Switchboard. Lets you selectively block Javascript, plugins or other resources and control third-party resources. It also features extensive privacy features like user-agent masquerading, referring blocking and so on. It effectively replaces NoScript and RequestPolicy. See the [old HTTP Switchboard wiki](https://github.com/gorhill/httpswitchboard/wiki/How-to-use-HTTP-Switchboard:-Two-opposing-views) for different ways how to use it.
  <https://github.com/gorhill/uMatrix> || [firefox-umatrix](https://aur.archlinux.org/packages/firefox-umatrix/) (AUR), [Chromium](Chromium.md)

  > **Warning:** Development of uMatrix has [ceased](https://github.com/uBlockOrigin/uMatrix-issues/issues/291#issuecomment-694988696). An alternative is uBlock Origin in [Hard Mode](https://github.com/gorhill/uBlock/wiki/Blocking-mode:-hard-mode) with similar, but more limited, functionality.

- **ScriptSafe** — Gives users control of the web and more secure browsing while emphasizing simplicity and intuitiveness. Due to the nature of this extension, this will break most sites! It is designed to learn over time with sites that you allow.
  <https://github.com/andryou/scriptsafe> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **[NoScript](https://en.wikipedia.org/wiki/NoScript)** — Disables JavaScript and Flash on any website not specifically whitelisted by the user. This extension will protect you from exploitation of security vulnerabilities by not letting anything but trusted sites (e.g: your bank, webmail) serve you executable content. Once installed, you can configure settings for NoScript by either clicking its icon on the toolbar or right clicking a page and navigating to NoScript. You will then have the option to enable/disable scripts for the current page, as well as any third party scripts that the page is linking to. Alternatively, you can choose to enable scripts temporarily for that session only. Be aware that a lot of modern websites use scripts for layout purposes, hence content may look different. For example, failed rendering due to missing fonts might occur on websites that load fonts at runtime via scripts, which were blocked by NoScript.

  > **Warning:** By default, NoScript allows JavaScript from some corporations you might not like. **It will affect your privacy**. To change this, in NoScript, click `Options` > `Per-site Permissions` and set to `UNTRUSTED` all the sites that you do not trust. Tor Browser, when using in the safer modes (where NoScript is used), already protects you.
  <https://noscript.net/> || [firefox-noscript](https://archlinux.org/packages/?name=firefox-noscript)

- **ScriptBlock** — Similar to NoScript, which is a Firefox add-on. Both extensions stop a website from executing any kind of JavaScript. However, ScriptBlock is a much simpler design thus it is easier to use. It blocks JavaScript by default. You can allow and temporary allow JavaScripts. Once you allow them to run, it lets all the JavaScripts run on that page so you might want ScriptBlock to work in conjunction with [Privacy Badger](Browser_extensions.md#automatic-tracker-blockers). It is also worth checking its default whitelist, which might be permissive to you.
  <https://github.com/compvid30/scriptblock> || [Chromium](Chromium.md)

- **Cookie AutoDelete** — Deletes cookies as soon as the tab closes. Supports automatic and manual cookie cleaning modes. (Support for clearing LocalStorage was added in version 2.1, but only for Firefox versions 58+. The same release added support for first party isolation, but only for Firefox versions 59+).
  <https://github.com/Cookie-AutoDelete/Cookie-AutoDelete> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **Vanilla Cookie Manager** — A cookie whitelist manager that automatically removes unwanted cookies. Cookies can be used for authentication, storing your site preferences or anything else that can be saved as text data. Unfortunately, they can also be used to track you. You could turn off cookies completely or just shut off third-party cookies. But that would also keep out useful cookies that many web apps rely upon to work (like Google Mail or Calendar). With Vanilla, you can select which cookies you want to keep on a whitelist. All unwanted cookies are deleted automatically (or manually if you prefer).
  <https://github.com/laktak/vanilla-chrome> || [Chromium](Chromium.md)

### Automatic tracker blockers

- **Privacy Badger** — Monitors third-party trackers loaded with web content. It blocks trackers once they appear on different sites. It does not block advertisements in the first place, but since a lot of ads are served based on tracking information, these are blocked as well. For more information on the mechanism, see its [FAQ](https://privacybadger.org/#How-is-Privacy-Badger-different-from-Disconnect%2c-Adblock-Plus%2c-Ghostery%2c-and-other-blocking-extensions).
  <https://privacybadger.org/> || [firefox-extension-privacybadger](https://aur.archlinux.org/packages/firefox-extension-privacybadger/) (AUR), [Chromium](Chromium.md)

- **Disconnect** — Aims to stop 2,000 third-party sites from tracking the user. It encrypts data sent to popular sites and claims to loads web pages 27 percent faster. Disconnect shows its users, in real time, how many tracking attempts from Google, Twitter, Facebook, and more are stopped. It categorizes tracking attempts into advertising, analytical, social, and content, which makes it easy to monitor how one is being tracked. Disconnect can also stop side-jacking, which utilizes stolen cookies to steal personal data. It is easy to use and well supported. Firefox gained a feature based on the Disconnect list; see [Firefox/Privacy#Tracking protection](Firefox/Privacy.md#tracking-protection).
  <https://disconnect.me/> || [Firefox](Firefox.md), [Chromium](Chromium.md)

### Noise generators

- **AdNauseam** — A lightweight browser extension that blends software tool and artware intervention to fight back against tracking by advertising networks. AdNauseam works like an ad-blocker (it is built atop uBlock-Origin) to silently simulate clicks on each blocked ad, confusing trackers as to one's real interests.
  <https://adnauseam.io/> || [Firefox](Firefox.md), [Chromium](Chromium.md)

### Redirection

- **LibRedirect** — A browser extension that redirects popular sites to alternative privacy friendly frontends
  <https://github.com/libredirect/browser_extension> || [Firefox](Firefox.md), [Chromium](Chromium.md)

### Miscellaneous

- **Decentraleyes** — Protects you against tracking through "free", centralized content delivery. It prevents a lot of requests from reaching networks like Google Hosted Libraries, and serves local files to keep sites from breaking. Complements regular content blockers.
  <https://decentraleyes.org/> || [firefox-decentraleyes](https://archlinux.org/packages/?name=firefox-decentraleyes), [Chromium](Chromium.md)

- **LocalCDN** — Decentraleyes fork with support for more libraries and features
  <https://localcdn.org/> || [Firefox](Firefox.md)

- **CanvasBlocker** — Blocks or fakes the JS-API for modifying \<canvas> to prevent Canvas-Fingerprinting. Firefox has a built-in anti-fingerprinting feature that can be enabled by setting `privacy.resistFingerprinting` to `true` in `about:config`.
  <https://github.com/kkapsner/CanvasBlocker/> || [Firefox](Firefox.md)

- **Privacy Settings** — Provides a toolbar panel for easily altering the browser's built-in privacy settings.
  <https://add0n.com/privacy-settings.html> || [Firefox](Firefox.md), [Chromium](Chromium.md)

## Website customization

Websites can be augmented using user style sheets and JavaScript [userscripts](https://en.wikipedia.org/wiki/userscript).

- **Stylus** — User style sheets manager, fork of defunct Stylish.
  <https://add0n.com/stylus.html> || [firefox-stylus](https://aur.archlinux.org/packages/firefox-stylus/) (AUR), [Chromium](Chromium.md)

- **Violentmonkey** — Open source userscript manager.
  <https://violentmonkey.github.io/> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **Tampermonkey** — Proprietary userscript manager.
  <https://tampermonkey.net/> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **Dark Reader** — Inverts brightness of web pages and aims to reduce eyestrain while browsing the web.
  <https://darkreader.org/> || [firefox-dark-reader](https://archlinux.org/packages/?name=firefox-dark-reader), [Chromium](Chromium.md)

- **Toggle Website Colors** — Replaces colors with user selected ones.
  <https://github.com/M-Reimer/togglewebsitecolors> || [Firefox](Firefox.md)

## Keyboard shortcuts

There are various extensions providing [vi](Vi.md)-style keyboard shortcuts.

- **Vimium** — Allows mouse-less browsing, has an experimental Firefox version.
  <https://github.com/philc/vimium> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **Vimium C** — A fork of Vimium with more customization and advanced features.
  <https://github.com/gdh1995/vimium-c> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **Vim-Vixen** — Vim-based browsing experience for Firefox.
  <https://github.com/ueokande/vim-vixen> || [Firefox](Firefox.md)

- **Krabby** — Allows mouse-less browsing, inspired by [Kakoune](Kakoune.md).
  <https://krabby.netlify.app> || [Chromium](Chromium.md), [Firefox](Firefox.md)

- **Tridactyl** — Replace Firefox's control mechanism with one modelled on Vim.
  <https://github.com/cmcaine/tridactyl> || [firefox-tridactyl](https://archlinux.org/packages/?name=firefox-tridactyl)

- **wasavi** — Can transform textareas into Vi editors.
  <https://github.com/akahuku/wasavi> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **VimFx** — Vim keyboard shortcuts for Firefox. Requires the LegacyFox shim. VimFx is a *bootstrapped extension* and thus works in contexts that WebExtensions can't (about: pages)
  <https://github.com/akhodakivskiy/VimFx> || [legacyfox](https://aur.archlinux.org/packages/legacyfox/) (AUR), [Firefox](Firefox.md)

## Edit text with external text editor

Extensions to edit `<textarea>`s with native [text editors](List_of_applications/Documents/text-editors.md):

- **Textern** — Add-on for editing text in your favorite external editor, requires [Python](Python.md) script, available as [firefox-extension-textern-native-git](https://aur.archlinux.org/packages/firefox-extension-textern-native-git/) (AUR).
  <https://github.com/jlebon/textern> || [Firefox](Firefox.md)

- **withExEditor** — View source, selection, and edit text with the external editor, requires [Node.js](Node.js.md).
  <https://github.com/asamuzaK/withExEditor> || [Firefox](Firefox.md), [Chromium](Chromium.md)

- **GhostText** — Use your text editor to write in your browser. Everything you type in the editor will be instantly updated in the browser (and vice versa). Has plugins for [Vim](Vim.md), [Emacs](Emacs.md), [Neovim](Neovim.md) and [Visual Studio Code](Visual_Studio_Code.md).
  <https://github.com/GhostText/GhostText> || [Firefox](Firefox.md), [Chromium](Chromium.md)

## Flash

Adobe Flash Player support ended on 31 December 2020. Most browsers also have stopped supporting plugins, relegating alternatives like [lightspark](https://aur.archlinux.org/packages/lightspark/) (AUR) to only work standalone.

On modern browsers, [Ruffle](https://ruffle.rs/) is a Flash Player emulator written in [Rust](Rust.md), available through the use of [WebAssembly](https://en.wikipedia.org/wiki/WebAssembly). Unlike the defunct Flash Player plugin and Lightspark, Ruffle is only available in browsers as an extension (e.g. for [Firefox](https://addons.mozilla.org/firefox/addon/ruffle_rs/) or [Chromium](https://chromewebstore.google.com/detail/ruffle-flash-emulator/)).

To run natively, Ruffle can be [installed](Help/Reading.md#installation-of-packages) with one of the [ruffle-git](https://aur.archlinux.org/packages/ruffle-git/) (AUR) or [ruffle-nightly-bin](https://aur.archlinux.org/packages/ruffle-nightly-bin/) (AUR) packages.

## See also

- [Firefox add-ons sorted by user counts](https://addons.mozilla.org/firefox/search/?sort=users)
- [List of Firefox extensions at Wikipedia](https://en.wikipedia.org/wiki/List_of_Firefox_extensions)

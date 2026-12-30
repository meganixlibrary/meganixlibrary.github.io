---
title: "Firefox/Tweaks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Firefox/Tweaks"
license: "GFDL-1.3-or-later"
categories: ["Web browser"]
revision: 870847
updated: "2026-04-11"
---

# Firefox/Tweaks

**Related articles**

- [Firefox](../Firefox.md)
- [Firefox/Profile on RAM](Profile_on_RAM.md)
- [Firefox/Privacy](Privacy.md)

> **This article or section is a candidate for merging with [Firefox#Tips and tricks](tips-and-tricks.md).** **Notes:** Also overlaps with [Firefox#Configuration](configuration.md); deciding if some particular topic should be here or on the main page is arbitrary. The "tweaks" are the backbone of the content related to Firefox, so they should be directly on the main page. The troubleshooting section can be split into a subpage if the result is deemed too long. (Discuss in [Talk:Firefox/Tweaks](https://wiki.archlinux.org/title/Talk:Firefox/Tweaks))

This page contains advanced Firefox configuration options and performance tweaks.

## Performance

Improving Firefox's performance is divided into parameters that can be inputted while running Firefox or otherwise modifying its configuration as intended by the developers, and advanced procedures that involve foreign programs or scripts.

> **Note:** Listed options may only be available for the latest version of Firefox.

This section contains advanced Firefox options for performance tweaking. For additional information see [these MozillaZine articles](https://kb.mozillazine.org/Category:Tweaking_preferences).

### Change Performance settings

Firefox automatically uses settings based on the computer's hardware specifications [\[1\]](https://support.mozilla.org/en-US/kb/performance-settings).

Adjusting these settings can be done in Preferences or by changing the `dom.ipc.processCount` value to `1-8` and `browser.preferences.defaultPerformanceSettings.enabled` to `false` manually in `about:config`.

However you may want to manually adjust this setting to increase performance even further or decrease memory usage on low-end devices.

In this case the **Content process limit** for the current [user](../Users_and_groups.md) has been increased to *4*:

`$ ps -e | grep 'Web Content'`
```
13991 tty1     00:00:04 Web Content
14027 tty1     00:00:09 Web Content
14031 tty1     00:00:20 Web Content
14040 tty1     00:00:26 Web Content
```

### WebRender

WebRender is a high-performance, GPU-accelerated 2D rendering engine written in Rust. It is the compositor that powers Firefox and the [Servo](https://en.wikipedia.org/wiki/Servo_%28software%29) browser engine project. As of Firefox 93, it is enabled by default for all users and uses hardware rendering by default if the hardware it is running on [supports at least OpenGL 3.0 or OpenGL ES 3.0 (as of 2021-04)](https://searchfox.org/mozilla-central/rev/2b3f6e5bf3ed0f13a08d0efbafeca57df6616ffa/gfx/webrender_bindings/WebRenderAPI.cpp#141) and [meets minimum driver requirements](https://searchfox.org/mozilla-central/source/widget/gtk/GfxInfo.cpp#680). If your system does not meet these requirements it will fallback to software rendering using [Software WebRender](https://bugzilla.mozilla.org/show_bug.cgi?id=1601053).

You can force GPU-accelerated WebRender for all tasks by setting `gfx.webrender.all` preference to `true` in `about:config`.

If you are experiencing rendering issues with up-to-date drivers on your machine, you can force-enable Software WebRender by setting the `gfx.webrender.software` preference to `true`.

> **Warning:** WebRender hardware rendering is disabled on many GPUs and drivers due to [critical issues with stability, rendering output and performance](https://github.com/servo/webrender/wiki/Driver-issues). If it is disabled on your hardware, forcing hardware rendering is not recommended.

### Turn off the disk cache

Every object loaded (html page, jpeg image, css stylesheet, gif banner) is saved in the Firefox cache for future use without the need to download it again. It is estimated that only a fraction of these objects will be reused, usually about 30%. This is because of very short object expiration time, updates or simply user behavior (loading new pages instead of returning to the ones already visited). The Firefox cache is divided into memory and disk cache and the latter results in frequent disk writes: newly loaded objects are written to memory and older objects are removed.

An alternative approach is to use `about:config` settings:

- Set `browser.cache.disk.enable` to `false`
- Verify that `browser.cache.memory.enable` is set to `true`, more information about this option can be found in the [browser.cache.memory Mozilla article](https://kb.mozillazine.org/Browser.cache.memory.enable)
- Add the entry `browser.cache.memory.capacity` and set it to the amount of KB you want to spare, or to `-1` for [automatic](https://kb.mozillazine.org/Browser.cache.memory.capacity#-1) cache size selection (skipping this step has the same effect as setting the value to `-1`)
  - The "automatic" size selection is based on a decade-old table that only contains settings for systems at or below 8GB of system memory. The following formula very closely approximates this table, and can be used to set the Firefox cache more dynamically: `41297 - (41606 / (1 + ((RAM / 1.16) ^ 0.75)))`, where `RAM` is in GB and the result is in KB.

This method has some drawbacks:

- The content of currently browsed webpages is lost if the browser crashes or after a reboot, this can be avoided using [anything-sync-daemon](../Anything-sync-daemon.md) or any similar periodically-syncing script so that cache gets copied over to the drive on a regular basis
- The settings need to be configured for each user individually

### Move disk cache to RAM

An alternative is to move the "disk" cache to a RAM disk, giving you a solution in between the two above. The cache will now be preserved between Firefox runs (including Firefox crash recovery), but will be discarded upon reboot (including OS crash).

To do this, go to `about:config` and set `browser.cache.disk.parent_directory` to `/run/user/UID/firefox`, where `UID` is your user's ID which can be obtained by running `id -u`.

> **Note:** The directory will be created after a browser restart. See also [\[2\]](https://kb.mozillazine.org/Browser.cache.disk.parent_directory#Caveats).

Open `about:cache` to verify the new disk cache location.

### Longer interval between session information record

Firefox stores the current session status (opened urls, cookies, history and form data) to the disk on a regular basis. It is used to recover a previous session in case of crash. The default setting is to save the session every 15 seconds, resulting in frequent disk access.

To increase the save interval to 10 minutes (600000 milliseconds) for example, change in `about:config` the setting of `browser.sessionstore.interval` to `600000`

To disable completely this feature, change `browser.sessionstore.resume_from_crash` to `false`.

### Defragment the profile's SQLite databases

> **Warning:** This procedure may damage the databases in such a way that sessions are not saved properly.

Firefox keeps bookmarks, history, passwords in SQLite databases. SQLite databases become fragmented over time and empty spaces appear all around. But, since there are no managing processes checking and optimizing the database, these factors eventually result in a performance hit. A good way to improve start-up and some other bookmarks and history related tasks is to defragment and trim unused space from these databases.

You can use [profile-cleaner](https://archlinux.org/packages/?name=profile-cleaner) to do this, while Firefox is **not** running:

**profile-cleaner usage example:**

| SQLite database | Size Before | Size After | % change |
|---|---|---|---|
| urlclassifier3.sqlite | 37 M | 30 M | 19 % |
| places.sqlite | 16 M | 2.4 M | 85 % |

Firefox provides a tool to defragment and optimize the places database, which is the source of most slowdowns and profile corruptions. To access this tool, open the `about:support` page, search for `Places Database` and click the `Verify Integrity` button.

### Cache the entire profile into RAM via tmpfs

If the system has memory to spare, `tmpfs` can be used to [cache the entire profile directory](Profile_on_RAM.md), which might result in increased Firefox responsiveness.

### Force-enable hardware video decoding

Although `media.hardware-video-decoding.enabled` is enabled by default, one may need to force-enable hardware video decoding by setting `media.hardware-video-decoding.force-enabled` to `true`.

### Automatically unload inactive tabs

To only unload tabs that are at least 1 hour inactive, set the following in `about:config`:

- `browser.tabs.unloadOnLowMemory` must be set to `true`
- `browser.low_commit_space_threshold_percent` to `100`
- `browser.tabs.min_inactive_duration_before_unload` to `3600000`

## Appearance

### Fonts

See the main article: [Font configuration](../Font_configuration.md)

#### Configure the DPI value

Modifying the following value can help improve the way fonts looks in Firefox if the system's DPI is below 96. Firefox, by default, uses 96 and only uses the system's DPI if it is a higher value. To force the system's DPI regardless of its value, type `about:config` into the address bar and set `layout.css.dpi` to **0**.

Note that the above method only affects the Firefox user interface's DPI settings. Web page contents still use a DPI value of 96, which may look ugly or, in the case of high-resolution displays, may be rendered too small to read. A solution is to change `layout.css.devPixelsPerPx` to system's DPI divided by 96. For example, if your system's DPI is 144, then the value to add is 144/96 = 1.5. Changing `layout.css.devPixelsPerPx` to **1.5** makes web page contents use a DPI of 144, which looks much better.

If this results in fonts that are undesirably large in releases after Firefox 103, change `browser.display.os-zoom-behavior` to zero. Then, type `ui.textScaleFactor` into the `about:config` search bar, select the circle next to 'number,' click the plus button to add the setting key, and edit its value to 100 times your `layout.css.devPixelsPerPx` value. For example, if that was set to 1.25, `ui.textScaleFactor` should be set to 125.

See also [HiDPI#Firefox](../HiDPI.md#firefox) for information about HiDPI displays and [\[3\]](https://www.sven.de/dpi/) for calculating the DPI.

#### Default font settings from Microsoft Windows

Below are the default font preferences when Firefox is installed in Microsoft Windows. Many web sites use the Microsoft fonts.

```
Proportional: Serif Size (pixels): 16
Serif: Times New Roman
Sans-serif: Arial
Monospace: Courier New Size (pixels): 13
```

### General user interface CSS settings

Firefox's user interface can be modified by editing the `userChrome.css` and `userContent.css` files in `~/.mozilla/firefox/profile/chrome/` (*profile_dir* is of the form *hash.name*, where the *hash* is an 8 character, seemingly random string and the profile *name* is usually *default*). You can find out the exact name by typing `about:support` in the URL bar, and searching for the `Profile Directory` field under the `Application Basics` section as described in the [Firefox documentation](https://support.mozilla.org/en-US/kb/profiles-where-firefox-stores-user-data#w_how-do-i-find-my-profile).

> **Note:**
> - The `chrome/` folder and `userChrome.css`/`userContent.css` files may not necessarily exist, so they may need to be created.
> - `toolkit.legacyUserProfileCustomizations.stylesheets` must be enabled in `about:config`.

This section only deals with the `userChrome.css` file which modifies Firefox's user interface, and not web pages.

#### Change the interface font

The setting effectively overrides the global GTK font preferences, and does not affect webpages, only the user interface itself:

`~/.mozilla/firefox/profile/chrome/userChrome.css`
```
* {
    font-family: "FONT_NAME";
}
```

#### Hide button icons

Enables text-only buttons:

`~/.mozilla/firefox/profile/chrome/userChrome.css`
```
.button-box .button-icon {
    display: none;
}
```

#### Hiding various tab buttons

These settings hide the arrows that appear to the horizontal edges of the tab bar, the button that toggles the "all tabs" drop-down list, and the plus sign button that creates a new tab.

`~/.mozilla/firefox/profile/chrome/userChrome.css`
```
/* Tab bar */

toolbarbutton#scrollbutton-up, toolbarbutton#scrollbutton-down {
    /* Hide tab scroll buttons */
    display: none;
}

.browser-toolbar > * #alltabs-button {
    /* Hide tab drop-down list */
    display: none;
}

.browser-toolbar > * #new-tab-button {
    /* Hide new-tab button */
    display: none;
}
```

#### Vertical/tree tabs

To place the tab bar in a sidebar/tree, use one of the following:

- Native vertical tabs (since [Firefox 140.0](https://www.firefox.com/en-US/firefox/140.0/releasenotes/))
- [Tree Style Tab](https://addons.mozilla.org/firefox/addon/tree-style-tab/)
- [Sidebery](https://addons.mozilla.org/firefox/addon/sidebery/)
- [Tabby](https://addons.mozilla.org/firefox/addon/tabby-window-tab-manager/)

Firefox addons cannot hide the native tab bar through its extension APIs - to do so, follow the setup/advanced instructions for your addon.

#### Hide title bar and window border

To replace the title bar with the tab bar, set `browser.tabs.inTitlebar` to `1` in `about:config`.

Or go to "More tools", then "Customize toolbar" and then at the bottom-left corner find checkbox named "Title Bar". Uncheck it. If the checkbox is missing, make sure the `XDG_CURRENT_DESKTOP` environment variable is correctly set and/or the `MOZ_GTK_TITLEBAR_DECORATION` environment variable is set to "client".

#### Auto-hide Bookmarks Toolbar

`~/.mozilla/firefox/profile/chrome/userChrome.css`
```
#PersonalToolbar {
    visibility: collapse !important;
}

#navigator-toolbox:hover > #PersonalToolbar {
    visibility: visible !important;
}
```

#### Remove sidebar width restrictions

`~/.mozilla/firefox/profile/chrome/userChrome.css`
```
/* remove maximum/minimum  width restriction of sidebar */
#sidebar {
    max-width: none !important;
    min-width: 0px !important;
}
```

#### Unreadable input fields with dark GTK themes

When using a dark [GTK](../GTK.md) theme, one might encounter Internet pages with unreadable input and text fields (e.g. text input field with white text on white background, or black text on dark background). This can happen because the site only sets either background or text color, and Firefox takes the other one from the theme. To prevent Firefox from using theme's colors and dark themes in web pages respectively confirm `browser.display.use_system_colors` and `widget.content.allow-gtk-dark-theme` are set to `false` in `about:config`.

Otherwise, if the previous modification did not solve the issue, it is possible to launch Firefox with a light GTK theme by adding a new string in `about:config` named `widget.content.gtk-theme-override` and setting it to a light theme like `Breeze:light` or `Adwaita:light`.

##### Override input field color with CSS

> **Note:** Related bug has been resolved starting with 68. [\[4\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1527048#c44)

The extension [Text Contrast for Dark Themes](https://addons.mozilla.org/firefox/addon/text-contrast-for-dark-themes/) sets the other color as needed to maintain contrast.

Alternatively set the standard colors explicitly for all web pages in `userContent.css` or using the [stylus add-on](https://addons.mozilla.org/firefox/addon/styl-us/). The style sheet is usually located in your profile folder (visit `about:profiles` for the path) in `chrome/userContent.css`, if not you can create it there.

The following sets input fields to standard black text / white background; both can be overridden by the displayed site, so that colors are seen as intended:

> **Note:** If you want `urlbar` and `searchbar` to be `white` remove the two first `:not` css selectors.

```
input:not(.urlbar-input):not(.textbox-input):not(.form-control):not([type='checkbox']):not([type='radio']), textarea, select {
    -moz-appearance: none !important;
    background-color: white;
    color: black;
}

#downloads-indicator-counter {
    color: white;
}
```

##### Change the GTK theme

To force Firefox to use a light theme (e.g. Adwaita) for both web content and UI, see [GTK#Themes](../GTK.md#themes).

##### Change the GTK theme for content process only

To force Firefox to use a light theme (e.g. Adwaita) for web content only:

1. Open `about:config` in the address bar.
2. Create a new `widget.content.gtk-theme-override` string type entry (`right mouse button` *> New > String*).
3. Set the value to the light theme to use for rendering purposes (e.g. `Adwaita:light`).
4. Restart Firefox.

### Web content CSS settings

This section deals with the `userContent.css` file in which you can add custom CSS rules for web content. Changes to this file will take effect once the browser is restarted.

This file can be used for making small fixes or to apply personal styles to frequently visited websites. Custom stylesheets for popular websites are available from sources such as [userstyles.org](https://userstyles.org/). You can install an add-on such as [superUserContent](https://addons.mozilla.org/firefox/addon/superusercontent/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2020-03-29—HTTP 404\] to manage themes. This add-on creates the directory `chrome/userContent.css.d` and applies changes to the CSS files therein when the page is refreshed.

#### Import other CSS files

`~/.mozilla/firefox/profile/chrome/userContent.css`
```
@import url("./imports/some_file.css");
```

#### Block certain parts of a domain

`~/.mozilla/firefox/profile/chrome/userContent.css`
```
@-moz-document domain(example.com) {
    div#header {
        background-image: none !important;
    } 
}
```

#### Add \[pdf\] after links to PDF files

`~/.mozilla/firefox/profile/chrome/userContent.css`
```
/* add '[pdf]' next to links to PDF files */
a[href$=".pdf"]:after {
    font-size: smaller;
    content: " [pdf]";
}
```

## Mouse and keyboard

### Mouse wheel scroll speed

To modify the default values (i.e. speed-up) of the mouse wheel scroll speed, go to `about:config` and search for `mousewheel.acceleration`. This will show the available options, modifying the following:

- Set `mousewheel.acceleration.start` to `1`.
- Set `mousewheel.acceleration.factor` to the desired number (`10` to `20` are common values).

Alternatively, to use system values (as how scrolling works in Chromium), set `mousewheel.system_scroll_override.enabled` to `false`.

Mozilla's recommendation for increasing the mousewheel scroll speed is to:

- Set `mousewheel.default.delta_multiplier_y` between `200` and `500` (default: `100`)

### Pixel-perfect trackpad scrolling

To enable one-to-one trackpad scrolling (as can be witnessed with GTK3 applications like Nautilus), set the `MOZ_USE_XINPUT2=1` [environment variable](../Environment_variables.md) before starting Firefox.

If scrolling is undesirably jerky, try enabling Firefox's *Use smooth scrolling* option under *Preferences > General > Browsing*.

### Enable touchscreen gestures

On [Wayland](../Wayland.md), touchscreen gestures are enabled by default.

On X11, make sure `dom.w3c_touch_events.enabled` is either set to 1 (*enabled*) or 2 (*default, auto-detect*), and set the `MOZ_USE_XINPUT2=1` [environment variable](../Environment_variables.md).

On some devices, it may be necessary to disable xinput's touchscreen gestures by running the following:

```
$ xsetwacom --set device Gesture off
```

### Mouse click on URL bar's behavior

In older versions of Firefox it was possible to tweak the behavior of the address bar in `about:config`, but this has been [removed in March 2020](https://bugzilla.mozilla.org/show_bug.cgi?id=333714).

In order to for example disable the behavior that selects the contents of the address bar on first click, or to allow to double click the URL to select it in full, see user contributed scripts such as <https://github.com/SebastianSimon/firefox-omni-tweaks>

### Smooth scrolling

In order to get smooth physics-based scrolling in Firefox, the `general.smoothScroll.msdPhysics` configurations can be changed to emulate a snappier behaviour like in other web browsers. For a quicker configuration, append the following to `~/.mozilla/firefox/your-profile/user.js` (requires restart):

```
user_pref("general.smoothScroll.lines.durationMaxMS", 125);
user_pref("general.smoothScroll.lines.durationMinMS", 125);
user_pref("general.smoothScroll.mouseWheel.durationMaxMS", 200);
user_pref("general.smoothScroll.mouseWheel.durationMinMS", 100);
user_pref("general.smoothScroll.msdPhysics.enabled", true);
user_pref("general.smoothScroll.other.durationMaxMS", 125);
user_pref("general.smoothScroll.other.durationMinMS", 125);
user_pref("general.smoothScroll.pages.durationMaxMS", 125);
user_pref("general.smoothScroll.pages.durationMinMS", 125);
```

Additionally the mouse wheel scroll settings have to be changed to react in a smooth way as well:

```
user_pref("mousewheel.min_line_scroll_amount", 30);
user_pref("mousewheel.system_scroll_override_on_root_content.enabled", true);
user_pref("mousewheel.system_scroll_override_on_root_content.horizontal.factor", 175);
user_pref("mousewheel.system_scroll_override_on_root_content.vertical.factor", 175);
user_pref("toolkit.scrollbox.horizontalScrollDistance", 6);
user_pref("toolkit.scrollbox.verticalScrollDistance", 2);
```

If you have troubles on machines with varying performance, try modifying the `mousewheel.min_line_scroll_amount` until it feels snappy enough.

For a more advanced configuration which modifies the mass-spring-damper parameters, see [AveYo's natural smooth scrolling configuration](https://github.com/AveYo/fox/blob/main/Natural%20Smooth%20Scrolling%20for%20user.js).

> **Note:** Kinetic scrolling feels loose on Wayland due to <https://bugzilla.mozilla.org/show_bug.cgi?id=1568722>, and can be turned off by going to `about:config` and turning off `apz.gtk.kinetic_scroll.enabled`. This will make it harder to scroll to the beginning and end of long pages, however.

### Jerky or choppy scrolling

Scrolling in Firefox can feel "jerky" or "choppy". A post on [MozillaZine](https://forums.mozillazine.org/viewtopic.php?f=8&t=2749475/) gives settings that work on Gentoo, but reportedly work on Arch Linux as well:

1. Set `mousewheel.min_line_scroll_amount` to 40
2. Set `general.smoothScroll` and `general.smoothScroll.pages` to **false**
3. Set `image.mem.min_discard_timeout_ms` to something really large such as 2100000000 but no more than 2140000000. Above that number Firefox will not accept your entry and complain with the error code: "The text you entered is not a number."
4. Set `image.mem.max_decoded_image_kb` to at least 512K

Now scrolling should flow smoothly.

### Set backspace's behavior

See [Firefox#Backspace does not work as the 'Back' button](troubleshooting.md#backspace-does-not-work-as-the-back-button).

### Disable middle mouse button clipboard paste

See [Firefox#Middle-click behavior](troubleshooting.md#middle-click-behavior).

### Emacs key bindings

To have Emacs/Readline-like key bindings active in text fields, see [GTK#Emacs key bindings](../GTK.md#emacs-key-bindings).

## Miscellaneous

### Remove full screen warning

Warning about video displayed in full screen mode (*… is now fullscreen*) can be disabled by setting `full-screen-api.warning.timeout` to `0` in `about:config`.

### Change the order of search engines in the Firefox Search Bar

To change the order search engines are displayed in:

- Open the drop-down list of search engines and click *Manage Search Engines...* entry.
- Highlight the engine you want to move and use *Move Up* or *Move Down* to move it. Alternatively, you can use drag-and-drop.

### "I'm Feeling Lucky" mode

Some search engines have a "feeling lucky" feature. For example, Google has "I'm Feeling Lucky".

To activate them, search for `keyword.url` in `about:config` and modify its value (if any) to the URL of the search engine.

For Google, set it to:

```
https://www.google.com/search?btnI=I%27m+Feeling+Lucky&q=
```

### Secure DNS with DNSSEC validator

You can enable [DNSSEC](../DNSSEC.md) support for safer browsing.

### Secure DNS with DNS over HTTPS

See [Domain name resolution#Application-level DNS](../Domain_name_resolution.md#application-level-dns).

### Adding magnet protocol association

In `about:config` set `network.protocol-handler.expose.magnet` to `false`. In case it does not exist, it needs to be created, right click on a free area and select *New > Boolean*, input `network.protocol-handler.expose.magnet` and set it to `false`.

The next time you open a magnet link, you will be prompted with a *Launch Application* dialogue. From there simply select your chosen [BitTorrent client](../List_of_applications/Internet/file-sharing.md#bittorrent-clients). This technique can also be used with other protocols: `network.protocol-handler.expose.<protocol>`.

### Prevent accidental closing

There are different approaches to handle this:

This behavior can be disabled with `browser.quitShortcut.disabled` property set to `true` in `about:config`

An alternative is to add a rule in your window manager configuration file. For example in [Openbox](../Openbox.md) add:

```
 <keybind key="C-q">
   <action name="Execute">
     <execute>false</execute>
   </action>
 </keybind>
```

in the *\<keyboard>* section of your `~/.config/openbox/rc.xml` file.

> **Note:** This will be effective for every application used under a graphic server.

The [Disable Ctrl-Q and Cmd-Q](https://addons.mozilla.org/firefox/addon/disable-ctrl-q-and-cmd-q/) extension can be installed to prevent unwanted closing of the browser.

> **Note:** This extension no longer works on Linux due to a [bug](https://bugzilla.mozilla.org/show_bug.cgi?id=1325692).

### Run Firefox inside an nspawn container

See [systemd-nspawn#Run Firefox](../Systemd-nspawn.md#run-firefox).

### Disable WebRTC audio post processing

If you are using the PulseAudio [PulseAudio#Microphone echo/noise cancellation](../PulseAudio/audio-post-processing.md#microphone-echonoise-cancellation), you probably do not want Firefox to do additional audio post processing.

To disable audio post processing, change the value of the following preferences to `false`:

- `media.getusermedia.audio.processing.aec.enabled` (Acoustic Echo Cancellation)
- `media.getusermedia.audio.processing.agc.enabled` (Automatic Gain Control)
- `media.getusermedia.audio.processing.noise.enabled` (Noise suppression)
- `media.getusermedia.audio.processing.hpf.enabled` (High-pass filter)

### Fido U2F authentication

Firefox supports the Fido [U2F](../Universal_2nd_Factor.md) authentication protocol. Install [libfido2](https://archlinux.org/packages/?name=libfido2) for the required udev rules.

### Force-enable WebGL

On some platforms WebGL may be [disabled](https://wiki.mozilla.org/Blocklisting/Blocked_Graphics_Drivers) even when the user desires to use it. To force-enable WebGL set `webgl.force-enabled` to `true`, to also force-enable WebGL anti-aliasing, set `webgl.msaa-force` to `true`.

If you get an error similar to this:

```
libGL error: MESA-LOADER: failed to retrieve device information
libGL error: image driver extension not found
libGL error: failed to load driver: i915
libGL error: MESA-LOADER: failed to retrieve device information
...
```

then you can try the solution explained in Firefox bug 1480755 [\[5\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1480755):

Set `security.sandbox.content.read_path_whitelist` to `/sys/`

### Prevent the download panel from opening automatically

As of Firefox 98, the download panel (with ongoing/recent downloads) always opens whenever a download starts.

You can disable this behavior by setting the `browser.download.alwaysOpenPanel` preference to `false` in `about:config`.

## See also

- [MozillaZine Wiki](https://kb.mozillazine.org/Knowledge_Base)
- [about:config entries MozillaZine article](https://kb.mozillazine.org/About:config_entries)
- [Firefox touch-ups that might be desired](https://linuxtidbits.wordpress.com/2009/08/01/better-fox-cat-and-weasel/)

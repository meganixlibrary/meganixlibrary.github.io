---
title: "Locale"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Locale"
license: "GFDL-1.3-or-later"
categories: ["Localization"]
revision: 889211
updated: "2026-10-31"
---

# Locale

**Related articles**

- [Environment variables](Environment_variables.md)
- [Localization](Localization.md)

[Locales](https://en.wikipedia.org/wiki/Locale_%28computer_software%29) are used by [glibc](https://archlinux.org/packages/?name=glibc) and other locale-aware programs or libraries for rendering text, correctly displaying regional monetary values, time and date formats, alphabetic idiosyncrasies, and other locale-specific standards.

## Generating locales

Locale names are typically of the form `language[_territory][.codeset][@modifier]`, where *language* is an [ISO 639 language code](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes), *territory* is an [ISO 3166 country code](https://en.wikipedia.org/wiki/ISO_3166-1#Codes), and *codeset* is a [character set](https://en.wikipedia.org/wiki/Character_encoding) or encoding identifier like [ISO-8859-1](https://en.wikipedia.org/wiki/ISO/IEC_8859-1) or [UTF-8](https://en.wikipedia.org/wiki/UTF-8). See [setlocale(3)](https://man.archlinux.org/man/setlocale.3).

For a list of enabled locales, run:

```
$ locale --all-locales
```

Before a locale can be enabled on the system, it must be generated. This can be achieved by uncommenting applicable entries in `/etc/locale.gen`, and running *locale-gen*. Equivalently, commenting entries disables their respective locales. While making changes, consider any localisations required by other users on the system, as well as specific [#Variables](Locale.md#variables).

For example for German, uncomment `de_DE.UTF-8 UTF-8` (in addition to `en_US.UTF-8 UTF-8` which is commonly used as a fallback for various tools):

`/etc/locale.gen`
```
...
#de_CH ISO-8859-1  
de_DE.UTF-8 UTF-8  
#de_DE ISO-8859-1  
...
#en_SG ISO-8859-1
en_US.UTF-8 UTF-8
#en_US ISO-8859-1
...
```

Save the file, and generate the locale:

```
# locale-gen
```

> **Note:**
> - A [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) runs `locale-gen` with every update of [glibc](https://archlinux.org/packages/?name=glibc). [\[1\]](https://gitlab.archlinux.org/archlinux/packaging/packages/glibc/-/blob/main/10-glibc-locale-gen.hook)
> - [UTF-8](https://en.wikipedia.org/wiki/UTF-8) is recommended over other character sets. [\[2\]](https://utf8everywhere.org/) Ensure the suffix appends with a dot, e.g. `en_US.UTF-8`; not all listed regional locales do (e.g. `en_IL UTF-8`).

## Setting the locale

To display the currently set locale and its related environment variables, type:

```
$ locale
```

The locale to be used, chosen among the previously generated ones, is set in `locale.conf` files. Each of these files must contain a new-line separated list of [environment variable](Environment_variables.md) assignments, having the same format as output by *locale*.

To list available locales which have been previously generated, run:

```
$ localedef --list-archive
```

Alternatively, using [localectl(1)](https://man.archlinux.org/man/localectl.1):

```
$ localectl list-locales
```

### Setting the system locale

To set the system locale, write the `LANG` variable to `/etc/locale.conf`, where `en_US.UTF-8` belongs to the **first column** of an uncommented entry in `/etc/locale.gen`:

`/etc/locale.conf`
```
LANG=en_US.UTF-8
```

Alternatively, run:

```
# localectl set-locale LANG=en_US.UTF-8
```

See [#Variables](Locale.md#variables) and [locale.conf(5)](https://man.archlinux.org/man/locale.conf.5) for details.

### Overriding system locale per user session

The system-wide locale can be overridden in each user session by creating or editing `$XDG_CONFIG_HOME/locale.conf` (usually `~/.config/locale.conf`).

The precedence of these `locale.conf` files is defined in `/etc/profile.d/locale.sh`.

> **Tip:**
> - This can also allow keeping the logs in `/var/log/` in English while using the local language in the user environment.
> - You can create a `/etc/skel/.config/locale.conf` file so that any new users added using *useradd* and the `-m` option will have `~/.config/locale.conf` automatically generated. See [Users and groups#Changing user defaults](Users_and_groups.md#changing-user-defaults).

### Make locale changes immediate

Once system and user `locale.conf` files have been created or edited, their new values will take effect for new sessions at login. To have the current environment use the new settings unset `LANG` and source `/etc/profile.d/locale.sh`:

```
$ unset LANG
$ source /etc/profile.d/locale.sh
```

> **Note:** The `LANG` variable has to be unset first, otherwise `locale.sh` will not update the values from `locale.conf`. Only new and changed variables will be updated; variables removed from `locale.conf` will still be set in the session.

### Other uses

Locale variables can also be defined with the standard methods as explained in [Environment variables](Environment_variables.md).

For example, in order to test or debug a particular application during development, it could be launched with something like:

```
$ LC_ALL=C.UTF-8 ./my_application.sh
```

Similarly, to set the locale for all processes run from the current shell (for example, during system installation):

```
$ export LC_ALL=C.UTF-8
```

## Variables

`locale.conf` files support the following environment variables.

- [LANG](Locale.md#lang-default-locale)
- [LANGUAGE](Locale.md#language-fallback-locales)
- `LC_ADDRESS`
- [LC_COLLATE](Locale.md#lc_collate-collation)
- `LC_CTYPE`
- `LC_IDENTIFICATION`
- `LC_MEASUREMENT`
- `LC_MESSAGES`
- `LC_MONETARY`
- `LC_NAME`
- `LC_NUMERIC`
- `LC_PAPER`
- `LC_TELEPHONE`
- [LC_TIME](Locale.md#lc_time-date-and-time-format)

Full meaning of the above `LC_*` variables can be found on manpage [locale(7)](https://man.archlinux.org/man/locale.7), whereas details of their definition are described on [locale(5)](https://man.archlinux.org/man/locale.5).

> **Note:** Programs follow the [priority order](https://www.gnu.org/software/gettext/manual/gettext.html#Locale-Environment-Variables) when looking up locale dependent values.

### LANG: default locale

The locale set for this variable will be used for all the `LC_*` variables that are not explicitly set.

> **Tip:** Assume that you are an English user in Spain, and you want your programs to handle numbers and dates according to Spanish conventions, and only the messages should be in English. Then you could set the `LANG` variable to `es_ES.UTF-8` and the `LC_MESSAGES` (user interface for message translation) variable to `en_US.UTF-8`.

### LANGUAGE: fallback locales

Programs which use [gettext](https://archlinux.org/packages/?name=gettext) for translations respect the `LANGUAGE` option in addition to the usual variables. This allows users to specify a [list](https://www.gnu.org/software/gettext/manual/gettext.html#The-LANGUAGE-variable) of locales that will be used in that order. If a translation for the preferred locale is unavailable, another from a similar locale will be used instead of the default. For example, an Australian user might want to fall back to British rather than US spelling:

`locale.conf`
```
LANG=en_AU.UTF-8
LANGUAGE=en_AU:en_GB:en
```

> **Note:** Many applications do not name or alias their English locale as `en` or `en_US`, but instead make it the default locale, which is `C`. If in `LANGUAGE` a non-English locale is placed after English, e.g. `LANGUAGE=en_US:en:es_ES`, then applications may choose the secondary locale despite English strings being available.[\[3\]](https://bugs.kde.org/show_bug.cgi?id=192019) The solution is to always explicitly place the `C` locale after English. E.g. `LANGUAGE=en_US:en:C:es_ES`.

### LC_TIME: date and time format

If `LC_TIME` is set to `en_US.UTF-8`, for example, the date format will be "MM/DD/YYYY". If wanting to use the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) date format of "YYYY-MM-DD" use:

`locale.conf`
```
LC_TIME=en_DK.UTF-8
```

You can print the current timestamp using your locale date and time format with `date +"%c"`.

[glibc](https://archlinux.org/packages/?name=glibc) 2.29 fixed a bug, `en_US.UTF-8` started showing in 12-hour format, as was intended. If wanting to use 24-hour format, use `LC_TIME=C.UTF-8`.

> **Note:** Programs do not necessarily respect this variable to format the date.

### LC_COLLATE: collation

This variable governs the collation rules used for sorting and regular expressions.

Setting the value to `C.UTF-8` can for example make the *ls* command sort dotfiles first, followed by uppercase and lowercase filenames:

`locale.conf`
```
LC_COLLATE=C.UTF-8
```

See also [\[4\]](https://superuser.com/a/448294).

### LC_ALL: troubleshooting

The locale set for this variable will always override `LANG` and all the other `LC_*` variables, whether they are set or not. If `LC_ALL` is set to `C` or `C.UTF-8`, it will also override `LANGUAGE`.

`LC_ALL` is the only `LC_*` variable which **cannot** be set in `locale.conf` files: it is meant to be used only for testing or troubleshooting purposes, for example in `/etc/profile`.

## Troubleshooting

For encoding problems, check [Character encoding#Troubleshooting](Character_encoding.md#troubleshooting).

### My system is still using wrong language

It is possible that the environment variables are redefined in other files than `locale.conf`. See [Environment variables#Defining variables](Environment_variables.md#defining-variables) for details.

If you are using a desktop environment, such as [GNOME](GNOME.md), its language settings may be overriding the settings in `locale.conf`.

[KDE](KDE.md) Plasma also allows to change the UI's language through the system settings. If the desktop environment is still using the default language after the modification, [deleting the file at](https://bbs.archlinux.org/viewtopic.php?pid=1435219#p1435219) `~/.config/plasma-localerc` (previously: `~/.config/plasma-locale-settings.sh`) should resolve the issue.

If you are using a display manager in combination with [accountsservice](https://archlinux.org/packages/?name=accountsservice), follow the instructions in [Display manager#Set language for user session](Display_manager.md#set-language-for-user-session).

[LightDM](LightDM.md) will automatically use [accountsservice](https://archlinux.org/packages/?name=accountsservice) to set a user's locale if it is installed. Otherwise, LightDM stores the user session configuration in `~/.dmrc`. It is possible that an unwanted locale setting is retrieved from there as well.

### Using a custom locale causes problems

When installing a locale that is not officially supported (e.g., [locale-en_xx](https://aur.archlinux.org/packages/locale-en_xx/) (AUR)), some problems can occur, like [dead/compose keys not working in some applications](https://youtrack.jetbrains.com/issue/IDEA-59679/Cannot-type-dead-keys-in-Linux#focus=Comments-27-5724886.0-0) or [applications reporting missing locales](https://git.suckless.org/tabbed/commit/aa5f91e0d54333e4da247528f5eacb721710d16d.html#h0-0-304). After installing a custom locale, manual intervention is required to resolve these problems. There are [two approaches](https://xyne.dev/projects/locale-en_xx/#usage) (replace `en_XX.UTF-8` with the identifier of your custom locale):

#### Set LC_CTYPE

Set `LC_CTYPE` to an officially supported locale (like `en_US.UTF-8`), e.g.:

`/etc/locale.conf`
```
LANG=en_XX.UTF-8
LC_CTYPE=en_US.UTF-8
```

#### Modify the Xlib database

Modify the Xlib database by adding the following:

`/usr/share/X11/locale/locale.dir`
```
en_US.UTF-8/XLC_LOCALE en_XX.UTF-8
en_US.UTF-8/XLC_LOCALE: en_XX.UTF-8
```

`/usr/share/X11/locale/compose.dir`
```
en_US.UTF-8/Compose en_XX.UTF-8
en_US.UTF-8/Compose: en_XX.UTF-8
```

#### Metric measurements with US locale

In some tools, the unit type is selected based on the `locale` settings; hence, temperatures are shown in Fahrenheit if US locales are used. If you wish to use Metric measurements with a US locale, to get temperatures in Celsius for example, adding `LC_MEASUREMENT=C.UTF-8` (or any locale for which `locale -ck LC_MEASUREMENT` returns `measurement=1`) to `/etc/locale.conf` should work if the tool searches for `LC_MEASUREMENT` rather than simply the country. [\[5\]](https://github.com/linux-nvme/nvme-cli/issues/2456)

## See also

- [Locales - glibc wiki](https://sourceware.org/glibc/wiki/Locales)
- [Gentoo:Localization/Guide](https://wiki.gentoo.org/wiki/Localization/Guide)
- [Supposedly 2008, or earlier, Gentoo wiki article](https://web.archive.org/web/20220715154210/http://wikigentoo.ksiezyc.pl/Locales.htm)
- [ICU's interactive collation testing](https://icu4c-demos.unicode.org/icu-bin/collation.html)
- [Free Standards Group Open Internationalisation Initiative](http://www.openi18n.org/)
- [The POSIX definition of a locale](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap07.html)
- [Locale environment variables](https://help.ubuntu.com/community/EnvironmentVariables#Locale_setting_variables)

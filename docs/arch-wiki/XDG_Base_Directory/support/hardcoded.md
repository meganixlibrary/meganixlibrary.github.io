---
title: "XDG Base Directory: Support: Hardcoded"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/XDG_Base_Directory#Hardcoded"
license: "GFDL-1.3-or-later"
aliases: ["XDG Base Directory support"]
categories: ["Freedesktop.org", "Configuration files", "Development"]
revision: 888864
updated: "2026-10-27"
part_of: "XDG_Base_Directory/support.md"
---

# XDG Base Directory: Support: Hardcoded

- **Application:** [adb](../../Android_Debug_Bridge.md) & [Android Studio](https://developer.android.com/studio/index.html)
  - **Legacy Path:** `~/.android/`
  - **Notes:** Despite [appearances otherwise](https://android.googlesource.com/platform/system/core/+/d5fcafaf41f8ec90986c813f75ec78402096af2d%5E%21/), adb will *always* generate `~/.android/adbkeys`, though it will try keys in `ADB_VENDOR_KEYS` as well.
- **Application:** [aegisub](https://archlinux.org/packages/?name=aegisub)
  - **Legacy Path:** `~/.aegisub/`
  - **Discussion:** [\[327\]](https://github.com/Aegisub/Aegisub/issues/226)
- **Application:** [alpine](../../Alpine.md)
  - **Legacy Path:** `~/.pinerc`, `~/.addressbook`, `~/.pine-debug[1-4]`, `~/.newsrc`, `~/.mailcap`, `~/.mime.types`, `~/.pine-interrupted-mail`
  - **Notes:**
    `alias alpine="alpine -p $XDG_CONFIG_HOME/alpine/pinerc"`

    In the above config file, some locations can be customized using options like `newsrc-path=` and `address-book=`.
- **Application:** [aMule](../../AMule.md)
  - **Legacy Path:** `~/.aMule`
  - **Discussion:** [\[328\]](https://bugs.amule.org/view.php?id=1308) [\[329\]](http://forum.amule.org/index.php?topic=18056) [\[330\]](https://github.com/amule-project/amule/issues/254)
- **Application:** [Apache Directory Studio](https://directory.apache.org/studio/)
  - **Legacy Path:** `~/.ApacheDirectoryStudio`
- **Application:** [ARandR](https://christian.amsuess.com/tools/arandr/)
  - **Legacy Path:** `~/.screenlayout`
  - **Discussion:** [\[331\]](https://gitlab.com/arandr/arandr/-/issues/45)
- **Application:** [Arduino](../../Arduino.md)
  - **Legacy Path:** `~/.arduino15`, `~/.jssc`
  - **Discussion:** [will not fix](https://github.com/arduino/Arduino/issues/3915)
- **Application:** [arduino-cli](https://archlinux.org/packages/?name=arduino-cli)
  - **Legacy Path:** `~/.arduino15/`
  - **Discussion:** [\[332\]](https://github.com/arduino/arduino-cli/pull/140)
  - **Notes:**
    `mv ~/.arduino15 $XDG_CONFIG_HOME/arduino15`

    Specify the new directories used by Arduino CLI in arduino-cli.yaml as mentioned in the documentation [here](https://arduino.github.io/arduino-cli/latest/configuration/). `alias arduino-cli='arduino-cli --config-file $XDG_CONFIG_HOME/arduino15/arduino-cli.yaml'`
- **Application:** [ASP.NET Core](https://dotnet.microsoft.com/en-us/apps/aspnet)
  - **Legacy Path:** `~/.aspnet`
  - **Discussion:** [\[333\]](https://github.com/dotnet/aspnetcore/issues/43278)
- **Application:** [Avidemux](http://fixounet.free.fr/avidemux/)
  - **Legacy Path:** `~/.avidemux6`
  - **Discussion:** [\[334\]](https://avidemux.org/smif/index.php/topic,19596.0.html)
- **Application:** [azote](https://archlinux.org/packages/?name=azote)
  - **Legacy Path:** `~/.azotebg`
  - **Discussion:** [\[335\]](https://github.com/nwg-piotr/azote/issues/154)
- **Application:** [Barony](https://github.com/TurningWheel/Barony)
  - **Legacy Path:** `~/.barony`
  - **Discussion:** [\[336\]](https://github.com/TurningWheel/Barony/issues/884)
- **Application:** [Bash](../../Bash.md)
  - **Legacy Path:** `~/.bashrc`, `~/.bash_history`, `~/.bash_profile`, `~/.bash_login`, `~/.bash_logout`
  - **Discussion:** [\[337\]](https://savannah.gnu.org/support/?108134) [\[338\]](https://savannah.gnu.org/patch/?10431)
  - **Notes:**
    `mkdir -p "$XDG_STATE_HOME"/bash`

    `HISTFILE="$XDG_STATE_HOME"/bash/history`

    `bashrc` can be sourced from a different location in `/etc/bash.bashrc`. Specify `--init-file <file>` as an alternative to `~/.bashrc` for interactive shells.
- **Application:** [Berkshelf](../../Chef.md)
  - **Legacy Path:** `~/.berkshelf/`
- **Application:** [chatty](https://archlinux.org/packages/?name=chatty)
  - **Legacy Path:** `~/.chatty/`
  - **Discussion:** [\[339\]](https://github.com/chatty/chatty/issues/273)
- **Application:** [chirp-next](https://aur.archlinux.org/packages/chirp-next/) (AUR)
  - **Legacy Path:** `~/.chirp/`
  - **Discussion:** [\[340\]](https://chirpmyradio.com/issues/8175)
  - **Notes:** Last developer response [here](https://web.archive.org/web/20210127040026/http://intrepid.danplanet.com/pipermail/chirp_devel/2020-July/005987.html)
- **Application:** [Cinnamon](../../Cinnamon.md)
  - **Legacy Path:** `~/.cinnamon/`
  - **Discussion:** [\[341\]](https://github.com/linuxmint/Cinnamon/issues/7807)
- **Application:** [cmake](https://archlinux.org/packages/?name=cmake)
  - **Legacy Path:** `~/.cmake/`
  - **Discussion:** [\[342\]](https://gitlab.kitware.com/cmake/cmake/-/issues/22480)
  - **Notes:** Used for the user package registry `~/.cmake/packages/<package>`, detailed in [cmake-packages(7) § User Package Registry](https://man.archlinux.org/man/cmake-packages.7#User_Package_Registry) and [the Package registry wiki page](https://gitlab.kitware.com/cmake/community/wikis/doc/tutorials/Package-Registry). Looks like it's hardcoded, for example in [cmFindPackageCommand.cxx](https://gitlab.kitware.com/cmake/cmake/blob/v3.12.1/Source/cmFindPackageCommand.cxx#L1221).
- **Application:** [cmus](https://archlinux.org/packages/?name=cmus)
  - **Legacy Path:** `~/.config/cmus`
  - **Discussion:** [\[343\]](https://github.com/cmus/cmus/pull/69)
  - **Notes:** [\[344\]](https://github.com/cmus/cmus/issues/1283)
- **Application:** [conan](https://aur.archlinux.org/packages/conan/) (AUR)
  - **Legacy Path:** `~/.conan/`
  - **Discussion:** [\[345\]](https://github.com/conan-io/conan/issues/2526)
  - **Notes:** `CONAN_USER_HOME="$XDG_CONFIG_HOME"` will set the directory in which `.conan/` is created. It was [designed to simplify CI](https://docs.conan.io/en/latest/reference/env_vars.html#conan-user-home), but can be used here too.
- **Application:** [Continue](https://marketplace.visualstudio.com/items?itemName=Continue.continue)
  - **Legacy Path:** `~/.continue/`
  - **Discussion:** [\[346\]](https://github.com/continuedev/continue/issues/5397) [\[347\]](https://github.com/continuedev/continue/issues/558) [\[348\]](https://github.com/continuedev/continue/pull/2251)
- **Application:** [darcs](../../List_of_applications/Utilities/development.md#version-control-systems)
  - **Legacy Path:** `~/.darcs/`
  - **Discussion:** [\[349\]](https://bugs.darcs.net/issue2453)
- **Application:** [dart](https://archlinux.org/packages/?name=dart)
  - **Legacy Path:** `~/.dart`, `~/.dart-tool`, `~/.dartServer`
  - **Discussion:** [\[350\]](https://github.com/dart-lang/sdk/issues/41560)
- **Application:** [dbus](../../D-Bus.md)
  - **Legacy Path:** `~/.dbus/`
  - **Discussion:** [\[351\]](https://gitlab.freedesktop.org/dbus/dbus/issues/46)
  - **Notes:** Consider using [dbus-broker](https://archlinux.org/packages/?name=dbus-broker), as it does not create or use this directory.
- **Application:** [devede](https://archlinux.org/packages/?name=devede)
  - **Legacy Path:** `~/.devedeng`
  - **Notes:** Hardcoded [here](https://gitlab.com/rastersoft/devedeng/blob/f0893b3ff7b14723bd148db35bdfe2d284156d19/src/devedeng/configuration_data.py#L111)
- **Application:** [Dia](https://wiki.gnome.org/Apps/Dia)
  - **Legacy Path:** `~/.dia/`
- **Application:** [dig](https://man.archlinux.org/man/dig.1)
  - **Legacy Path:** `~/.digrc`
- **Application:** [dotnet-sdk](https://archlinux.org/packages/?name=dotnet-sdk)
  - **Legacy Path:** `~/.dotnet/`, `~/.templateengine`
  - **Discussion:** [\[352\]](https://github.com/dotnet/cli/issues/7569)
- **Application:** [dropbox](../../Dropbox.md)
  - **Legacy Path:** `~/.dropbox/`
  - **Discussion:** [\[353\]](https://github.com/dropbox/nautilus-dropbox/issues/5)
- **Application:** [Eclipse](../../Eclipse.md)
  - **Legacy Path:** `~/.eclipse/`
  - **Discussion:** [\[354\]](https://bugs.eclipse.org/bugs/show_bug.cgi?id=200809)
  - **Notes:** Option `-Dosgi.configuration.area=@user.home/.config/..` overrides but must be added to `"$ECLIPSE_HOME"/eclipse.ini"` rather than command line which means you must have write access to `$ECLIPSE_HOME`. (Arch Linux hard-codes `$ECLIPSE_HOME` in `/usr/bin/eclipse`)
- **Application:** [emacs-slime](https://archlinux.org/packages/?name=emacs-slime)
  - **Legacy Path:** `~/.slime/`
  - **Discussion:**
    [\[355\]](https://github.com/slime/slime/issues/610)

    [\[356\]](https://github.com/slime/slime/pull/787)
- **Application:** [equalx](https://aur.archlinux.org/packages/equalx/) (AUR)
  - **Legacy Path:** `~/.equalx/`
  - **Discussion:** [\[357\]](https://bugs.launchpad.net/equalx/+bug/2014460)
- **Application:** [feh](../../Feh.md)
  - **Legacy Path:** `~/.fehbg`
  - **Discussion:** [\[358\]](https://github.com/derf/feh/issues/627)
- **Application:** [Fetchmail](https://www.fetchmail.info/)
  - **Legacy Path:** `~/.fetchmailrc`
- **Application:** [Flatpak](../../Flatpak.md)
  - **Legacy Path:** `~/.var/`
  - **Discussion:** [\[359\]](https://github.com/flatpak/flatpak/issues/46) [\[360\]](https://github.com/flatpak/flatpak.github.io/issues/191) [will not fix](https://github.com/flatpak/flatpak/issues/1651)
- **Application:** [gitkraken](https://aur.archlinux.org/packages/gitkraken/) (AUR)
  - **Legacy Path:** `~/.gitkraken/`
  - **Discussion:** [\[361\]](https://feedback.gitkraken.com/suggestions/197923/support-for-moving-the-config-directory-on-linux)
- **Application:** [google-cloud-cli](https://aur.archlinux.org/packages/google-cloud-cli/) (AUR)
  - **Legacy Path:** `~/.gsutil/`
  - **Discussion:** [\[362\]](https://github.com/GoogleCloudPlatform/gsutil/issues/991)
- **Application:** [gphoto2](https://archlinux.org/packages/?name=gphoto2)
  - **Legacy Path:** `~/.gphoto`
  - **Discussion:** [\[363\]](https://github.com/gphoto/gphoto2/issues/249)
- **Application:** [gramps](https://archlinux.org/packages/?name=gramps)
  - **Legacy Path:** `~/.gramps/`
  - **Discussion:** [\[364\]](https://gramps-project.org/bugs/view.php?id=8025)
  - **Notes:** 2022 Support XDG base directory specification (for next release Gramps 5.2 ) - Patch <https://github.com/gramps-project/gramps/pull/1368>
- **Application:** [groovy](https://archlinux.org/packages/?name=groovy)
  - **Legacy Path:** `~/.groovy/`
- **Application:** [grsync](https://archlinux.org/packages/?name=grsync)
  - **Legacy Path:** `~/.grsync/`
  - **Discussion:** [\[365\]](https://sourceforge.net/p/grsync/feature-requests/15/)
- **Application:** [gtk-recordMyDesktop](https://recordmydesktop.sourceforge.net/about.php)
  - **Legacy Path:** `~/.gtk-recordmydesktop`
- **Application:** [hplip](https://archlinux.org/packages/?name=hplip)
  - **Legacy Path:** `~/.hplip/`
  - **Discussion:** [\[366\]](https://bugs.launchpad.net/hplip/+bug/307152)
- **Application:** [hstr](https://aur.archlinux.org/packages/hstr/) (AUR)
  - **Legacy Path:** `~/.hstr_blacklist`, `~/.hstr_favorites`
  - **Discussion:** [\[367\]](https://github.com/dvorka/hstr/issues/461)
  - **Notes:** [Recent pull request](https://github.com/dvorka/hstr/pull/560) to fix this
- **Application:** [hunspell](https://archlinux.org/packages/?name=hunspell)
  - **Legacy Path:** `~/.hunspell_default`
  - **Notes:** [\[368\]](https://github.com/hunspell/hunspell/pull/637)
- **Application:** [hydrogen](https://archlinux.org/packages/?name=hydrogen)
  - **Legacy Path:** `~/.hydrogen/`
  - **Discussion:** [\[369\]](https://github.com/hydrogen-music/hydrogen/issues/643)
- **Application:** [idris](https://www.idris-lang.org/)
  - **Legacy Path:** `~/.idris`
  - **Discussion:** [\[370\]](https://github.com/idris-lang/Idris-dev/pull/3456)
- **Application:** [itch-setup-bin](https://aur.archlinux.org/packages/itch-setup-bin/) (AUR)
  - **Legacy Path:** `~/.itch`
  - **Discussion:** [will not fix](https://github.com/itchio/itch/issues/2356)
  - **Notes:** You can move the Game install location in the app settings.
- **Application:** [Java](../../Java.md) OpenJDK
  - **Legacy Path:** `~/.java/fonts`
  - **Discussion:** [\[371\]](https://bugzilla.redhat.com/show_bug.cgi?id=1154277) [\[372\]](https://bugs.openjdk.org/browse/JDK-8290140)
  - **Notes:** `_JAVA_OPTIONS=-Djava.util.prefs.userRoot="$XDG_CONFIG_HOME"/java`
- **Application:** [Java](../../Java.md) OpenJFX
  - **Legacy Path:** `~/.java/webview`
- **Application:** [jgmenu](https://archlinux.org/packages/?name=jgmenu)
  - **Legacy Path:** `~/.jgmenu-lockfile`
  - **Discussion:** [\[373\]](https://github.com/johanmalm/jgmenu/blob/3e48121dc28d06efb23c7901b7e138c2de167a84/src/lockfile.c#L11) [\[374\]](https://github.com/johanmalm/jgmenu/blob/4e45d04502fc5f77392bef0ff33b7bada0cf07d1/src/jgmenu_run#L7)
- **Application:** [jitsi-meet](https://aur.archlinux.org/packages/jitsi-meet/) (AUR)
  - **Legacy Path:** `~/Downloads`
  - **Discussion:** [libjitsi#518](https://github.com/jitsi/libjitsi/issues/518)
  - **Notes:** Download dir hardcoded to `~/Downloads` rather than `XDG_DOWNLOAD_DIR` (from [XDG user directories](../../XDG_user_directories.md))
- **Application:** [Jmol](https://sourceforge.net/projects/jmol/)
  - **Legacy Path:** `~/.jmol/`
  - **Discussion:** [\[375\]](https://sourceforge.net/p/jmol/feature-requests/261/)
- **Application:** [jsignpdf](https://aur.archlinux.org/packages/jsignpdf/) (AUR)
  - **Legacy Path:** `~/.JSignPdf`
  - **Discussion:** [\[376\]](https://github.com/intoolswetrust/jsignpdf/issues/252)
- **Application:** [julia](https://julialang.org/)
  - **Legacy Path:** `~/.juliarc.jl`, `~/.julia_history`, `~/.julia`
  - **Discussion:** [\[377\]](https://github.com/JuliaLang/julia/issues/4630) [\[378\]](https://github.com/JuliaLang/julia/issues/10016)
  - **Notes:**
    The trailing `:$JULIA_DEPOT_PATH` is necessary. See [\[379\]](https://docs.julialang.org/en/v1/manual/environment-variables/#JULIA_DEPOT_PATH)
    ```
    JULIA_DEPOT_PATH="$XDG_DATA_HOME/julia:$JULIA_DEPOT_PATH"
    JULIAUP_DEPOT_PATH="$XDG_DATA_HOME/julia"
    ```
- **Application:** [kotlin](https://archlinux.org/packages/?name=kotlin)
  - **Legacy Path:** `~/.kotlinc_history`
  - **Notes:** Related Konan issue: [\[380\]](https://youtrack.jetbrains.com/issue/KT-40763)
- **Application:** [Kubernetes](../../Kubernetes.md)
  - **Legacy Path:** `~/.kube/`
  - **Discussion:** [\[381\]](https://github.com/kubernetes/kubectl/issues/942)[\[382\]](https://github.com/kubernetes/kubernetes/issues/56402)[\[383\]](https://github.com/kubernetes/kubernetes/issues/115522)
  - **Notes:**
    ```
    KUBECONFIG="$XDG_CONFIG_HOME/kube/config"
    KUBECACHEDIR="$XDG_CACHE_HOME/kube"
    ```
- **Application:** [lbdb](https://aur.archlinux.org/packages/lbdb/) (AUR)
  - **Legacy Path:** `~/.lbdbrc, ~/.lbdb/`
  - **Discussion:** [\[384\]](https://github.com/RolandRosenfeld/lbdb/blob/eb162aa9da36f699cf821c6487210c7979fcd8ee/TODO#L18)
- **Application:** [LightDM](../../LightDM.md)
  - **Legacy Path:** `~/.dmrc`
  - **Discussion:** [\[385\]](https://github.com/canonical/lightdm/issues/59)
  - **Notes:** Usually made by the greeter when setting a session. If you use autologin, you can modify `lightdm.conf` as explained in [LightDM#Enabling autologin](../../LightDM.md#enabling-autologin)
- **Application:** [lldb](https://lldb.llvm.org/)
  - **Legacy Path:** `~/.lldb`, `~/.lldbinit`, `~/.lldb/lldb-widehistory`
  - **Discussion:** [\[386\]](https://github.com/llvm/llvm-project/issues/71426)
- **Application:** [llpp](../../Llpp.md)
  - **Legacy Path:** `~/.config/llpp.conf`
  - **Discussion:** [\[387\]](https://github.com/moosotc/llpp/issues/180) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2022-09-23—HTTP 404\] (repo was deleted)
  - **Notes:** Added in [3ab86f0](https://repo.or.cz/w/llpp.git/commit/3ab86f0) but subsequently reverted in [old:e253c9f1](https://repo.or.cz/w/llpp.git/commit/e253c9f1)/[new:e253c9f1](https://github.com/criticic/llpp/commit/e253c9f1ca971b4298cfee889820ad60bded54af)
- **Application:** [LMMS](../../LMMS.md)
  - **Legacy Path:** `~/.lmmsrc.xml`
  - **Discussion:** [\[388\]](https://github.com/LMMS/lmms/issues/5869)
- **Application:** [maliit-keyboard](https://aur.archlinux.org/packages/maliit-keyboard/) (AUR)
  - **Legacy Path:** `~/.presage`
  - **Notes:** Maliit Keyboard uses an old, unmaintained library called Presage that creates `~/.presage`. In 2024, Maliit Keyboard [dropped their Presage dependency](https://github.com/maliit/keyboard/pull/146) but as of version 2.3.1, this has not yet been included in a release. In the meantime, compile the master branch of [maliit-keyboard](https://aur.archlinux.org/packages/maliit-keyboard/) (AUR).
- **Application:** [man-db](https://archlinux.org/packages/?name=man-db)
  - **Legacy Path:** `~/.manpath`
  - **Discussion:** [\[389\]](https://gitlab.com/man-db/man-db/-/issues/39)
- **Application:** [mathomatic](https://www.mathomatic.org/)
  - **Legacy Path:** `~/.mathomaticrc`, `~/.matho_history`
  - **Notes:** History can be moved by using `rlwrap mathomatic -r` with the `RLWRAP_HOME` environment set appropriately.
- **Application:** [MediaWiki](../../MediaWiki.md)
  - **Legacy Path:** `~/.mweval_history` and `~/.mwsql_history` (if $HOME is defined)
  - **Notes:**
    If $HOME is not defined: `[MediaWiki]/maintenance/.mweval_history` and `[MediaWiki]/maintenance/.mwsql_history`.

    Generated by the maintenance scripts [eval.php](https://github.com/wikimedia/mediawiki/blob/master/maintenance/eval.php#L99-L100) and [sql.php](https://github.com/wikimedia/mediawiki/blob/master/maintenance/sql.php#L124-L125).
- **Application:** [megacmd](https://aur.archlinux.org/packages/megacmd/) (AUR)
  - **Legacy Path:** `~/.megaCmd/`
  - **Discussion:** [\[390\]](https://github.com/meganz/MEGAcmd/issues/403)
- **Application:** [Minecraft](../../Minecraft.md)
  - **Legacy Path:** `~/.minecraft/`
  - **Discussion:** [will not fix](https://bugs.mojang.com/browse/MCL-2563)
  - **Notes:** Third-party launcher [prismlauncher](https://archlinux.org/packages/?name=prismlauncher) does not use the legacy path. Others found in [Minecraft#Minecraft_mod_launchers](../../Minecraft.md#minecraft-mod-launchers) may also use different paths.
- **Application:** [minicom](https://archlinux.org/packages/?name=minicom)
  - **Legacy Path:** `~/.minirc.dfl`
  - **Notes:** Upstream has a TODO entry for supporting configuration files under `~/.config/minicom`. [\[391\]](https://salsa.debian.org/minicom-team/minicom/-/blob/fe9ff103/TODO#L27)
- **Application:** [mongodb](https://www.mongodb.org/)
  - **Legacy Path:** `~/.mongorc.js`, `~/.dbshell`
  - **Discussion:** [\[392\]](https://jira.mongodb.org/browse/DOCS-5652?jql=text%20~%20%22.mongorc.js%22)
  - **Notes:** [This Stack Overflow thread](https://stackoverflow.com/questions/22348604/the-mongorc-js-is-not-found-but-there-is-one/22349050#22349050) suggests a partial workaround using command-line switch `--norc`.
- **Application:** [Mono](../../Mono.md)
  - **Legacy Path:** `~/.mono/`
  - **Discussion:** [\[393\]](https://github.com/mono/mono/pull/12764)
- **Legacy Path:** `~/.netrc`
  - **Notes:** Like `~/.ssh`, many programs expect this file to be here. These include projects like curl (`CURLOPT_NETRC_FILE`), [ftp](../../Category/File_Transfer_Protocol.md) (`NETRC`), [s-nail](../../S-nail.md) (`NETRC`), etc. While some of them offer alternative configurable locations, many do not such as w3m, wget and lftp.
- **Application:** [nim](https://archlinux.org/packages/?name=nim)
  - **Legacy Path:** `~/.nimble`
  - **Discussion:**
    [\[394\]](https://github.com/nim-lang/nimble/issues/217)

    [\[395\]](https://github.com/nim-lang/Nim/issues/11340)
  - **Notes:** Nimble will [try to load](https://github.com/nim-lang/nimble/#configuration) `~/.config/nimble/nimble.ini` at startup, set `nimbleDir` there. You will have to change `nimblepath` in the Nim compiler [configuration file](https://nim-lang.org/docs/nimc.html#compiler-usage-configuration-files) as well.
- **Application:** [nyx](https://archlinux.org/packages/?name=nyx)
  - **Legacy Path:** `~/.nyx`
  - **Notes:** The project is not currently maintained
- **Application:** [oh-my-bash-git](https://aur.archlinux.org/packages/oh-my-bash-git/) (AUR)
  - **Legacy Path:** `~/.osh-update`
- **Application:** [Ollama](../../Ollama.md)
  - **Legacy Path:** `~/.ollama`
  - **Discussion:** [\[396\]](https://github.com/jmorganca/ollama/issues/228)
  - **Notes:**
    Model locations can be set with:

    `OLLAMA_MODELS=$XDG_DATA_HOME/ollama/models`

    Source: [\[397\]](https://github.com/jmorganca/ollama/pull/897)
- **Application:** [openshot](https://aur.archlinux.org/packages/openshot/) (AUR)
  - **Legacy Path:** `~/.openshot_qt`
  - **Discussion:** [\[398\]](https://github.com/OpenShot/openshot-qt/issues/2440) [\[399\]](https://github.com/OpenShot/openshot-qt/issues/4477)
- **Application:** [OpenSSH](../../OpenSSH.md)
  - **Legacy Path:** `~/.ssh`
  - **Discussion:** [won't fix](https://web.archive.org/web/20190925004614/https://bugzilla.mindrot.org/show_bug.cgi?id=2050)
  - **Notes:** Assumed to be present by many ssh daemons and clients such as DropBear and OpenSSH.
- **Application:** [palemoon](https://www.palemoon.org/)
  - **Legacy Path:** `~/.moonchild productions`
  - **Discussion:** [\[400\]](https://forum.palemoon.org/viewtopic.php?f=5&t=9639)
- **Application:** [parsec-bin](https://aur.archlinux.org/packages/parsec-bin/) (AUR)
  - **Legacy Path:** `~/.parsec`
- **Application:** [pcsxr](https://aur.archlinux.org/packages/pcsxr/) (AUR)
  - **Legacy Path:** `~/.pcsxr`
  - **Notes:** A `-cfg` flag exists, but can only be set relative to `~/.pcsxr`.
- **Application:** [perf](https://perf.wiki.kernel.org/index.php/Main_Page)
  - **Legacy Path:** `~/.debug`
  - **Notes:** Hardcoded in [tools/perf/util/config.c](https://github.com/torvalds/linux/blob/7d42e98182586f57f376406d033f05fe135edb75/tools/perf/util/config.c#L35). Commit: [\[401\]](https://github.com/torvalds/linux/commit/45de34bbe3e1b8f4c8bc8ecaf6c915b4b4c545f8)
- **Application:** [perl](../../Perl.md)
  - **Legacy Path:** `~/.cpan`, `~/perl5`
  - **Discussion:** [\[402\]](https://github.com/andk/cpanpm/issues/149)
  - **Notes:** Perl5's [CPAN](https://github.com/andk/cpanpm) expects `~/.cpan`
- **Application:** [phoronix-test-suite](https://aur.archlinux.org/packages/phoronix-test-suite/) (AUR)
  - **Legacy Path:** `~/.phoronix-test-suite`
  - **Discussion:** [\[403\]](https://github.com/phoronix-test-suite/phoronix-test-suite/issues/453)
  - **Notes:** Partial workaround: [\[404\]](https://github.com/phoronix-test-suite/phoronix-test-suite/blob/ebcde81fcd5cd63956e5f8db5664262b5fd4ceb9/pts-core/pts-core.php#L123)
- **Application:** various [shells](../../Command-line_shell.md) and [display managers](../../Display_manager.md)
  - **Legacy Path:** `~/.profile`
- **Application:** [psensor](https://archlinux.org/packages/?name=psensor)
  - **Legacy Path:** `~/.psensor`
  - **Discussion:** [\[405\]](https://gitlab.com/jeanfi/psensor/-/issues/38)
- **Application:** [pulumi](https://archlinux.org/packages/?name=pulumi)
  - **Legacy Path:** `~/.pulumi`
  - **Discussion:** [\[406\]](https://github.com/pulumi/pulumi/issues/2534)
- **Application:** [python-streamlit](https://archlinux.org/packages/?name=python-streamlit)
  - **Legacy Path:** `~/.streamlit`
  - **Discussion:** [\[407\]](https://github.com/streamlit/streamlit/issues/2068)
- **Application:** [python-sympy](https://archlinux.org/packages/?name=python-sympy)
  - **Legacy Path:** `~/.sympy-history`
  - **Discussion:** [\[408\]](https://github.com/sympy/sympy/issues/26363)
- **Application:** [python-tensorflow](https://archlinux.org/packages/?name=python-tensorflow)
  - **Legacy Path:** `~/.keras`
  - **Discussion:** [\[409\]](https://github.com/tensorflow/tensorflow/issues/38831)
  - **Notes:** The issues is for `tf.keras` module
- **Application:** [quilt](https://archlinux.org/packages/?name=quilt)
  - **Legacy Path:** `~/.quiltrc`
  - **Notes:** Fallback to `/etc/quilt.quiltrc` if `~/.quiltrc` does not exist.
- **Application:** [Qt Designer](https://doc.qt.io/qt-5/qtdesigner-manual.html)
  - **Legacy Path:** `~/.designer`
  - **Discussion:** [\[410\]](https://bugreports.qt.io/browse/QTCREATORBUG-26093)
  - **Notes:** Fixed in upstream, scheduled for release with QT 7 (see Discussion link)
- **Application:** [R](../../R.md)
  - **Legacy Path:**
    `./.Rdata`\
    `~/.Rprofile`\
    `~/.Renviron`\
    `~/.Rhistory`\
    `~/.R/`
  - **Notes:**
    Partial solution (`./.Rdata` and `~/.R/licensed` remain unchanged):
    ```
    R_PROFILE_USER="${XDG_CONFIG_HOME}/R/.Rprofile"
    R_ENVIRON_USER="${XDG_CONFIG_HOME}/R/.Renviron"
    R_HISTFILE="${XDG_STATE_HOME}/R/history"
    R_MAKEVARS_USER="${XDG_CONFIG_HOME}/R/Makevars"
    R_CHECK_ENVIRON="${XDG_CONFIG_HOME}/R/check.Renviron"
    R_BUILD_ENVIRON="${XDG_CONFIG_HOME}/R/build.Renviron"
    R_REPOSITORIES="${XDG_CONFIG_HOME}/R/repositories"
    ```
- **Application:** [RedNotebook](https://rednotebook.sourceforge.net/)
  - **Legacy Path:** `~/.rednotebook`
  - **Discussion:** [\[411\]](https://github.com/jendrikseipp/rednotebook/issues/404)
- **Application:** [Remarkable](https://remarkableapp.github.io/linux.html)
  - **Legacy Path:** `~/.remarkable`
- **Application:** [renderdoc](https://archlinux.org/packages/?name=renderdoc)
  - **Legacy Path:** `~/.renderdoc`
  - **Discussion:** [will not fix](https://github.com/baldurk/renderdoc/pull/1741)
- **Application:** [repo](https://gerrit.googlesource.com/git-repo/)
  - **Legacy Path:** `~/.repoconfig`
  - **Discussion:** [\[412\]](https://bugs.chromium.org/p/gerrit/issues/detail?id=13997)
- **Application:** [rpm](https://wiki.archlinux.org/title/Creating_packages_for_other_distributions)
  - **Legacy Path:** `~/.rpmrc` `~/.rpmmacros`
  - **Discussion:** [Backlog](https://github.com/rpm-software-management/rpm/issues/2153)
  - **Notes:** Workaround is to use --rcfile and --macros however this come with sideeffects.
- **Application:** [run-mailcap](https://aur.archlinux.org/packages/run-mailcap/) (AUR)
  - **Legacy Path:** `~/.mailcap`
  - **Notes:** `MAILCAPS="$XDG_CONFIG_HOME/mailcap"`
- **Application:** [SANE](../../SANE.md)
  - **Legacy Path:** `~/.sane/`
  - **Notes:** `scanimage` creates a `.cal` file there
- **Application:** [sbcl](https://archlinux.org/packages/?name=sbcl)
  - **Legacy Path:** `~/.sbclrc`
  - **Notes:**
    `/etc/sbclrc`
    ```
    (require :asdf)
    (setf sb-ext:*userinit-pathname-function*
          (lambda () (uiop:xdg-config-home #P"sbcl/sbclrc")))
    ```

    Note that this requires root privileges and will change the location of `~/.sbclrc` for all users. This can be mitigated by checking for an existing `~/.sbclrc` inside the `lambda` form.
- **Application:** [SeaMonkey](https://www.seamonkey-project.org/)
  - **Legacy Path:** `~/.mozilla/seamonkey`
  - **Discussion:** [\[413\]](https://bugzil.la/726939)
- **Application:** [Signal Desktop](https://signal.org/)
  - **Discussion:** [\[414\]](https://github.com/signalapp/Signal-Desktop/issues/4975)
  - **Notes:** Currently keeps messages in `~/.config/Signal`
- **Application:** [Snap](../../Snap.md)
  - **Legacy Path:** `~/snap/`
  - **Discussion:** [\[415\]](https://bugs.launchpad.net/ubuntu/+source/snapd/+bug/1575053)
- **Application:** [Solfege](https://www.gnu.org/software/solfege/solfege.html)
  - **Legacy Path:** `~/.solfege`, `~/.solfegerc`, `~/lessonfiles`
  - **Discussion:** [\[416\]](https://savannah.gnu.org/bugs/index.php?50251)
- **Application:** [SpamAssassin](https://spamassassin.apache.org/)
  - **Legacy Path:** `~/.spamassassin`
- **Application:** [Steam](../../Steam.md)
  - **Legacy Path:** `~/.steam`, `~/.steampath`, `~/.steampid`
  - **Discussion:** [\[417\]](https://github.com/ValveSoftware/steam-for-linux/issues/1890)
  - **Notes:** Many game engines (Unity 3D, Unreal) follow the specification, but then individual game publishers hardcode the paths in [Steam Auto-Cloud](https://www.ctrl.blog/entry/flatpak-steamcloud-xdg) causing game-saves to sync to the wrong directory.
- **Application:** [stellarium](https://archlinux.org/packages/?name=stellarium)
  - **Legacy Path:** `~/.stellarium/`
  - **Discussion:** [\[418\]](https://github.com/Stellarium/stellarium/issues/76)
- **Application:** [Storybook](https://storybook.js.org)
  - **Legacy Path:** `~/.storybook/`
  - **Discussion:** [\[419\]](https://github.com/storybookjs/storybook/discussions/34405)
- **Application:** [stremio](https://aur.archlinux.org/packages/stremio/) (AUR)
  - **Legacy Path:** `~/.stremio-server/`
  - **Discussion:** [\[420\]](https://github.com/Stremio/stremio-features/issues/268)
- **Application:** [sts4](https://github.com/spring-projects/sts4)
  - **Legacy Path:** `~/.sts4`
  - **Discussion:** [\[421\]](https://github.com/spring-projects/sts4/issues/601)
  - **Notes:** Pass JVM arg `-Dlanguageserver.boot.symbolCacheDir=$XDG_CACHE_HOME/sts4/symbolCache`
- **Application:** [sweethome3d](https://archlinux.org/packages/?name=sweethome3d)
  - **Legacy Path:** `~/.eteks/sweethome3d`
  - **Discussion:** [\[422\]](https://sourceforge.net/p/sweethome3d/bugs/1256/)
- **Application:** [TeamSpeak](../../TeamSpeak.md)
  - **Legacy Path:** `~/.ts3client`
  - **Notes:** `TS3_CONFIG_DIR="$XDG_CONFIG_HOME/ts3client"`
- **Application:** [terraform](https://archlinux.org/packages/?name=terraform)
  - **Legacy Path:** `~/.terraform.d/`
  - **Discussion:** [\[423\]](https://github.com/hashicorp/terraform/issues/15389)
- **Application:** [tllocalmgr](https://gitlab.archlinux.org/remy/texlive-localmanager)
  - **Legacy Path:** `~/.texlive`
- **Application:** [urlview](https://aur.archlinux.org/packages/urlview/) (AUR)
  - **Legacy Path:** `~/.urlview`
  - **Notes:** Use fork [urlview-xdg-git](https://aur.archlinux.org/packages/urlview-xdg-git/) (AUR) instead. The fork will use `XDG_CONFIG_HOME/urlview/config`
- **Application:** [viber](https://aur.archlinux.org/packages/viber/) (AUR)
  - **Legacy Path:** `~/.ViberPC`
- **Application:** [vimperator](http://www.vimperator.org/)
  - **Legacy Path:** `~/.vimperatorrc`
  - **Discussion:** [\[424\]](https://web.archive.org/web/20200514081339/http://www.mozdev.org/pipermail/vimperator/2009-October/004848.html)
  - **Notes:**
    `VIMPERATOR_INIT=":source $XDG_CONFIG_HOME/vimperator/vimperatorrc"`

    `VIMPERATOR_RUNTIME="$XDG_CONFIG_HOME"/vimperator`
- **Application:** [visidata](https://archlinux.org/packages/?name=visidata)
  - **Legacy Path:** `~/.visidata`
  - **Discussion:** [\[425\]](https://github.com/saulpw/visidata/issues/487)
- **Application:** [wego](https://aur.archlinux.org/packages/wego/) (AUR)
  - **Legacy Path:** `~/.wegorc`
  - **Discussion:** [\[426\]](https://github.com/schachmat/wego/issues/116)
- **Application:** [wpa_cli](https://w1.fi/)
  - **Legacy Path:** `~/.wpa_cli_history`
  - **Notes:** `alias wpa_cli='HOME=$XDG_STATE_HOME wpa_cli'`
- **Application:** [x2goclient](https://aur.archlinux.org/packages/x2goclient/) (AUR)
  - **Legacy Path:** `~/.x2goclient`
  - **Notes:** `alias x2goclient="x2goclient --home=$HOME/.config"`
- **Application:** [xfig](https://aur.archlinux.org/packages/xfig/) (AUR)
  - **Legacy Path:** `~/.xfig`, `~/.xfigrc`
- **Application:** [xivlauncher](https://aur.archlinux.org/packages/xivlauncher/) (AUR)
  - **Legacy Path:** `~/.xlcore`
  - **Notes:**
    Use fork [xivlauncher-rb](https://aur.archlinux.org/packages/xivlauncher-rb/) (AUR)

    and `XL_MAKE_SYMLINK=0`
- **Application:** [xpdf](https://archlinux.org/packages/?name=xpdf)
  - **Legacy Path:** `~/.xpdfrc`
  - **Discussion:** [\[427\]](https://forum.xpdfreader.com/viewtopic.php?p=45060&sid=ef425114578015df4600847a5330a5ce)
- **Application:** [xrdp](https://aur.archlinux.org/packages/xrdp/) (AUR)
  - **Legacy Path:** `~/thinclient_drives`
  - **Notes:** For the directory `~/thinclient_drives`, you may consider editing `/etc/xrdp/sesman.ini` and modifying the section `[Chansrv]` following the example config.
- **Application:** [XVim2](https://github.com/XVimProject/XVim2)
  - **Legacy Path:** `~/.xvimrc`
  - **Discussion:** [\[428\]](https://github.com/XVimProject/XVim2/issues/389)
- **Application:** [yabridge-bin](https://aur.archlinux.org/packages/yabridge-bin/) (AUR)
  - **Legacy Path:** `~/.vst/yabridge/`, `~/.vst3/yabridge/`, `~/.clap/yabridge/`
  - **Discussion:** [will not fix](https://github.com/robbert-vdh/yabridge/issues/191)
- **Application:** [YARD](https://yardoc.org)
  - **Legacy Path:** `~/.yard`
  - **Discussion:** [\[429\]](https://github.com/lsegal/yard/issues/1230)
  - **Notes:** Would accept Pull Request if anyone want to implement it.
- **Application:** [zenmap](https://archlinux.org/packages/?name=zenmap)
  - **Legacy Path:** `~/.zenmap`
  - **Discussion:** [\[430\]](https://seclists.org/nmap-dev/2012/q2/163) [\[431\]](https://github.com/nmap/nmap/issues/590)
- **Application:** [zoom](https://aur.archlinux.org/packages/zoom/) (AUR)
  - **Legacy Path:** `~/.zoom`
  - **Notes:** Unrecommended: setting the following variable moves the contents of .zoom but the directory itself always gets created. Moreover, it breaks some functionalities eg. being able to start a meeting. `SSB_HOME="$XDG_DATA_HOME"/zoom`
- **Application:** [zotero-bin](https://aur.archlinux.org/packages/zotero-bin/) (AUR)
  - **Legacy Path:** `~/.zotero` `~/Zotero`
  - **Discussion:** [\[432\]](https://github.com/zotero/zotero/issues/1203)
  - **Notes:** `~/Zotero` default location for data can be changed from GUI: Edit -> Preferences -> Advanced -> Data Directory Location -> Custom

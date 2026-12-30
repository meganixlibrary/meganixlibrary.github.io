---
title: "Citrix"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Citrix"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 869185
updated: "2026-03-15"
---

# Citrix

[Citrix Workspace App](https://en.wikipedia.org/wiki/Citrix_Workspace_App) (previously known as Citrix Receiver and ICA Client) is the client component of [XenDesktop](https://en.wikipedia.org/wiki/XenDesktop) (desktop virtualization software) and [XenApp](https://en.wikipedia.org/wiki/XenApp) (application virtualization software), developed by [Citrix Systems](https://en.wikipedia.org/wiki/Citrix_Systems).

## Components

The Citrix client for Linux is made up of several different components that support different functionalities

### Wfica

> **This article or section needs expansion.** **Reason:** Describe wfica and usage (Discuss in [Talk:Citrix](https://wiki.archlinux.org/title/Talk:Citrix))

### Storebrowse

> **This article or section needs expansion.** **Reason:** Describe storebrowse and usage (Discuss in [Talk:Citrix](https://wiki.archlinux.org/title/Talk:Citrix))

### USB device sharing daemon

> **This article or section needs expansion.** **Reason:** Describe usb daemon setup and usage (Discuss in [Talk:Citrix](https://wiki.archlinux.org/title/Talk:Citrix))

### Browser Extension

> **This article or section needs expansion.** **Reason:** Describe browser extension setup and usage (Discuss in [Talk:Citrix](https://wiki.archlinux.org/title/Talk:Citrix))

### Citrix "Light" (HTML5)

The Citrix web portal offers a selection between the client installed by the [icaclient](https://aur.archlinux.org/packages/icaclient/) (AUR) and [icaclient-beta](https://aur.archlinux.org/packages/icaclient-beta/) (AUR) packages or a "light" version, which is an in-browser HTML5 client.

When the non-light version is selected, launching an app or desktop will download an `.ica` file which will presumably be opened by [xdg-open](Xdg-utils.md#xdg-open) via mimetype association, launching wfica with that file as a parameter.

When attempting to change between light and non-light clients, the web portal runs a "detection" process that consists of attempting to open a `receiver://` URL in hopes that it launches [#Wfica](Citrix.md#wfica) with some (undocumented?) parameters that cause it to reach out to the server and confirm it's existence. An example url:

`Example URL`
```
receiver://mycitrixstore.example.com/Citrix/SomeStoreName/clientAssistant/reportDetectionStatus/YWN0aW9uPWRldGVjdCZzZXJ2ZXJQcm90b2NvbFZlcnNpb249MSZ0cmFuc3BvcnQ9aHR0cHMmdGlja2V0PUNEVF9DWW1iQ1NwVEhYQVUzNlV6TlVhQjluVU0xNFlNZ0U0ZzBuNzlJbVVZIXdiQ0dITk1fT2Uwc29jdnM2IUxhejc5JnN0YVRpY2tldD0lM0IxMCUzQlNUQTI3MzM2Nzk1MCUzQjJCQkJCOTE5QjMzMUQ0NjFBOTZCMTMyNzA0MjFGMA--
```

Base64 decoding the last part of the path (without the trailing `--`) yields some parameters:

```
action=detect&serverProtocolVersion=1&transport=https&ticket=CDT_P60O444L4irtqULhRwG7IXUM14YMgE4g0n79ImUY!wbCGHNM_Oe0socvs6!Laz79&staTicket=%3B10%3BSTA870316507%3BA89D18163F87E2AD54720A2FE08FF6
```

### MIME Associations

- `*.ica` - ini-style files that wfica uses to launch and connect to remote applications and desktops.
- `*.cr` XML file describing a Citrix Store. Launched with `Storebrowse` to add the described Store to the local client. Example content:

```
<?xml version="1.0" encoding="utf-8"?>
<Services version="1.0" xmlns="http://www.citrix.com/ServiceRecord">
    <Service type="store">
        <SRID>1468423568</SRID>
        <Name>SomeStore</Name>
        <Address>https://citrix.example.com/Citrix/SomeStore/discovery</Address>
        <Gateways>
            <Gateway Name="Some Store" Default="true" Edition="Enterprise"
                Auth="DomainAndRSA" RewriteMode="NONE">
                <Location>https://citrix.example.com/</Location>
            </Gateway>
        </Gateways>
        <Beacons>
            <Internal>
                <Beacon>https://citrix.example.com</Beacon>
            </Internal>
            <External>
                <Beacon>https://www.citrix.com</Beacon>
                <Beacon>https://www.google.com</Beacon>
            </External>
        </Beacons>
    </Service>
</Services>
```

- `receiver://` URL schema associated with Citrix web portal's discovery of local clients

## Installation

[Install](Help/Reading.md#installation-of-packages) the [icaclient](https://aur.archlinux.org/packages/icaclient/) (AUR) package. It includes the `wfica.desktop` file, so Arch knows how to open ica files.

## TLS/SSL Certificates

Because ICAClient uses SSL you may need a security certificate to connect to the server, check with the server administrator. If there is a certificate download and place it in `/usr/lib/ICAClient/keystore/cacerts/`.

You may then receive the error `You have not chosen to trust the issuer of the server's security certificate. (SSL Error 61)`.

There may be several reasons for this:

- **You do not have the root Certificate Authority (CA) certificates.**: These are already installed on most systems, they are part of the core package [ca-certificates](https://archlinux.org/packages/?name=ca-certificates), but they are not where ICAClient looks for them. Since versions 13.1, Citrix needs the certificates in separate files. You need to run the following commands as root:

```
# cd /opt/Citrix/ICAClient/keystore/cacerts/
# cp /etc/ca-certificates/extracted/tls-ca-bundle.pem .
# awk 'BEGIN {c=0;} /BEGIN CERT/{c++} { print > "cert." c ".pem"}' < tls-ca-bundle.pem
```

You may also need to download your CA's intermediate certificates and store them in the same directory.

Changes to your certificate directory will likely require rehashing links for openssl to find them properly. Skipping this step might result in Citrix still giving certificate errors. To do this, use this command (borrowed from [\[1\]](https://help.ubuntu.com/community/CitrixICAClientHowTo#A5._Add_more_SSL_certificates))

> **This article or section is out of date.** **Reason:** After the last \[April 2018\] openssl upgrade, the *c_rehash* command is broken in Arch. \[unless the command has not been deprecated upstream, this should be a [bug report](https://bugs.archlinux.org/)\] (Discuss in [Talk:Citrix](https://wiki.archlinux.org/title/Talk:Citrix))

```
# c_rehash /opt/Citrix/ICAClient/keystore/cacerts/
```

Instead of using `c_rehash` which no longer works the `openssl rehash` command can be used instead.

```
# openssl rehash /opt/Citrix/ICAClient/keystore/cacerts/
```

## Audio support

### PulseAudio

Citrix Receiver uses [ALSA](https://en.wikipedia.org/wiki/Advanced_Linux_Sound_Architecture). If you use [Pulse Audio](https://en.wikipedia.org/wiki/Pulse_Audio), install [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa).

To get audio input into Citrix Receiver, in `~/.ICAClient/wfclient.ini`, add `AllowAudioInput=True` anywhere in the `[WFClient]` section.

As of client 2012 - December 2020 Citrix has introduced additional audio redirection: <https://docs.citrix.com/en-us/citrix-workspace-app-for-linux/configure-xenapp.html#audio> . If your audio device is no longer detected within the Citrix Workspace App, you may need to disable this new functionality following the instructions provided.

### PipeWire

[PipeWire](PipeWire.md)—although not officially supported—interacts with Citrix much in the same way [PulseAudio](PulseAudio.md) does. Install [pipewire-alsa](https://archlinux.org/packages/?name=pipewire-alsa) to allow Citrix to redirect audio and make sure you have `AllowAudioInput=True` in your `~/.ICAClient/wfclient.ini` like described above.

Citrix also checks for the `/usr/bin/pulseaudio` binary to be present on the system and aborts audio redirection otherwise. For this reason you also need to create a dummy executable with the following content[\[2\]](https://lists.opensuse.org/archives/list/factory@lists.opensuse.org/message/P3BQM6LE2JSJXSYVE6TF7D52NRETIB6O/):

`/usr/bin/pulseaudio`
```
#!/bin/sh
if [ "$1" == "--version" ]; then
    pactl info | grep Server\ Name | sed -e "s/Server Name: //"
else
    echo "This is a dummy file for apps that check if PulseAudio is available by checking for the binary existing"
fi
```

Make it [executable](Help/Reading.md#make-executable).

## Endpoint Analysis (EPA)

If your company has activated the optional endpoint analysis to check if your computer meets certain requirements, you will have to install another component, the EPA-Plugin. It seems like it was a browser plugin using the legacy NPAPI, but now it is just an application the browser calls with a protocol handler for "nsgcepa://". Here is what you have to do to get it running:

- Step 1. Download the EPA plugin from your company's Citrix gateway. Opening the URL of your company's Citrix gateway will try to start the endoint check immediately, which (of course) fails, because you have not installed the EPA plugin, yet. Under the error message you will see a button for downloading `nsepa.deb`. Download it.

- Step 2. Transform the Debian package into an Arch package with debtap. You might need to install [debtap](https://aur.archlinux.org/packages/debtap/) (AUR) first.
  ```
  # debtap nsepa.deb
  ```

  Call the package "nsepa" and use the suggested version. Install it like so:
  ```
  # pacman -U nsepa-1.0.0.35-1-x86_64.pkg.tar.xz
  ```

Recent versions of the EPA are linked to [libcurl-gnutls](https://archlinux.org/packages/?name=libcurl-gnutls) and you are done now. Unfortunately your company might use and old version that has the following problem:

```
$ ldd /opt/Citrix/Browser-EPA/nsgcepa
/opt/Citrix/Browser-EPA/nsgcepa: /usr/lib/libcurl.so.4: version `CURL_OPENSSL_3' not found (required by /opt/Citrix/Browser-EPA/nsgcepa)
	linux-vdso.so.1 (0x00007fff33f4f000)
	libX11.so.6 => /usr/lib/libX11.so.6 (0x00007fe4401d9000)
        [...]
```

As you can see, the nsgcepa executable (which is the main executable of nsepa) has been linked to a libcurl.so.4 that contains the "CURL_OPENSSL_3" symbol. I think this is a patched version from Ubuntu and I could not find an Arch package providing it, not even [libcurl-compat](https://archlinux.org/packages/?name=libcurl-compat). Unfortunately you have to find an appropriate lib for yourself. I found one in the Steam runtime under `~/.local/share/Steam/ubuntu12_32/steam-runtime/usr/lib/x86_64-linux-gnu`.

- Troubleshooting-Step 1. Create a directory for patched library files and copy libcurl.so.4 into it. Also copy dependencies.

```
# mkdir /opt/Citrix/lib
$ cd ~/.local/share/Steam/ubuntu12_32/steam-runtime/usr/lib/x86_64-linux-gnu
# cp libcurl.so.4 /opt/Citrix/lib
# cp libhogweed.so.4 libnettle.so.6 librtmp.so.0 libidn.so.11 /opt/Citrix/lib
```

- Troubleshooting-Step 2. In order to use these libs instead of your system's libs, we have to fiddle with the way nsgcepa is being called. There is a .desktop file provided in the nsepa package for that: `/opt/Citrix/Browser-EPA/nsgcepa.desktop`. Change the Exec line to:
  ```
  Exec=env LD_LIBRARY_PATH=/opt/Citrix/lib LD_PRELOAD=/opt/Citrix/lib/libcurl.so.4 /opt/Citrix/Browser-EPA/nsgcepa
  ```

- Troubleshooting-Step 3. The .desktop file had already been copied to where the system expects it to be: `/usr/share/applications/`. Overwrite it with your new one.
  ```
  $ cp /opt/Citrix/Browser-EPA/nsgcepa.desktop /usr/share/applications/
  ```

Now go to you company's Citrix URL again. The EPA should run. If it does not, you should check if the protocol handler for "nsgcepa://" works:

```
$ xdg-open nsgcepa://something.com
```

If it answers "gio: nsgcepa://something.com: The specified location is not supported" or "klauncher said: Unknown protocol 'nsgcepa'" you need to add the protocol handler manually:

```
$ xdg-mime default nsgcepa.desktop x-scheme-handler/nsgcepa
```

If the EPA still fails you should ask your company's Citrix Netscaler admins if they have disabled Linux logins completely. It seems like there is no corresponding error message for that case, instead the error message is the same as if you do not have installed the EPA plugin at all.

## Tips and tricks

### Remember Sign out/Disconnect preference

If clicking 'Disconnect' always asks you wether to disconnect or sign out, add `CloseDialogVersion=1` in `~/.ICAClient/wfclient.ini` anywhere in the `[WFClient]` section. Then only 'Disconnect' is available, and the choice can be remembered. See <https://docs.citrix.com/en-us/citrix-workspace-app-for-linux/session-experience.html#enable-sustainability-feature>

### Create .desktop entries for Subscribed Desktops and Applications

The [#Storebrowse](Citrix.md#storebrowse) component can generate .desktop files for Desktops and Applications that have been "subscribed to" (starred in the interface).

```
$ storebrowse https://mystore.example.com --subscribed --details 0x100000
```

The same command can be used to remove them by passing a slightly different value to `details`:

```
$ storebrowse https://mystore.example.com --subscribed --details 0x200000
```

The values for the `--details` flag can be found in the [Storebrowse documentation](https://docs.citrix.com/en-us/citrix-workspace-app-for-linux/storebrowse#details)

## Troubleshooting

- If you have issues opening a Citrix connection under Firefox you may need to set the Citrix Receiver plugin to 'Always Activate' under the Firefox Add-ons Manager plugin settings.
- If Firefox downloads the *.ica* file instead of opening Citrix, go to *Settings > General > Files and Applications* and choose 'Ask whether to open or save files' under *Applications*.
- [perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo) may be required to correctly interpret the *.ica* file mimeinfo and open it as per the setup in `wfica.desktop`.
- If you have cursor alignment issues under Citrix and you have multiple displays connected to your machine you may need to disable all but one when using Citrix.
- If you have sticky Control Ctrl key issues after logging to session you may resolve it using this [guide](https://looselytyped.blogspot.com/2014/08/fixing-sticky-control-key-issues-with.html)
- On [i3](I3.md), Citrix might go full screen and grab all keyboard input. A workaround is to disable full screen mode. See <https://bbs.archlinux.org/viewtopic.php?id=242398>.

  > **Tip:** In case the keyboard in Sway is not working properly, setting `TWIMode=*` might help.

`~/.ICAClient/All_Regions.ini`
```
[Virtual Channels\Seamless Windows]
TWIMode=0

[Virtual Channels\Thinwire Graphics]
DesiredColor=8
ApproximateColors=*
DesiredHRES=1024
DesiredVRES=768
ScreenPercent=*
UseFullScreen=false
TWIFullScreenMode=false
NoWindowManager=false
```

- If `Alt+Tab` does not work in a remote Citrix session on GNOME Wayland, these two settings will enable key passthrough.

```
$ gsettings set org.gnome.mutter.wayland xwayland-grab-access-rules "['Wfica']"
$ gsettings set org.gnome.mutter.wayland xwayland-allow-grabs true
```

- If ICAClient is flooding the [journal](Systemd/Journal.md) with error messages, a simple fix is to disable all logging in Citrix Workspace Preferences.
- If your timezone inside the VDI is reset to UTC when starting session from Firefox, you might need to go to `about:config` and set `privacy.resistFingerprinting=false`. This feature spoofs the browser's timezone to UTC which is then redirected to the Citrix session.

Note: at the time of writing the `privacy.resistFingerprinting.exemptedDomains` setting cannot be used to exclude your company's self-service portal because it's still under testing and not fully working. This might not be the case in the future anymore.

### Chromium/Google Chrome

If you have problems launching Citrix applications with Chromium, just go to `chrome://extensions` and disable "Citrix Receiver for Linux".

> **Note:** If you are running Xfce and Chromium is opening the .ica files in the wrong application (e.g. a text editor), make sure you have [xorg-xprop](https://archlinux.org/packages/?name=xorg-xprop) installed.

### Log file fills disk when using Smartcard

At time of writing (Jan 2026), the Smartcard component is configured to log traces by default, writing many lines to `~/.ICAClient/logs/AuthManSvr.log` per second about polling the Smartcard, eventually filling up the disk. This log level is not controlled by Citrix's normal logging settings.

Instead, you have to change this in `/opt/Citrix/ICAClient/config/AuthManConfig.xml` by setting the `TracingEnabled` key to `false`:

```
...
        <key>TracingEnabled</key>
        <value>false</value>
...
```

### Microsoft Teams audio redirection troubleshooting

Citrix VDIs have a special Teams client "Optimized for Citrix." This client redirects audio and video to be rendered on the client via webrtp.

Logs for this redirection are written to `/tmp/hdxrtcengine` with no apparent way to change their location.

#### Audio devices detected by Windows, but not by MS Teams

Check whether the HdxRtcEngine process is running on your client machine:

```
$ ps -ef | grep HdxRtcEngine
```

If not, the process might have crashed. Look for any libraries that are not installed or loaded from the wrong path:

```
$ ldd /opt/Citrix/ICAClient/util/HdxRtcEngine
```

In most cases you might be missing some of them. In particular `libunwind` might be installed in a different path from the one Citrix is trying to load it from. In such case execute the following to fix that:

```
# ln -s /usr/lib/libunwind.so /usr/lib/libunwind.so.1
```

Another thing that might be crashing the `HdxRtcEngine` process is an incompatible version (at the time of writing) of [gpsd](https://archlinux.org/packages/?name=gpsd). Downgrading to version 3.18-2 from the [Arch Linux Archive](https://wiki.archlinux.org/title/Arch_Linux_Archive) may fix the issue:

```
# pacman -U https://archive.org/download/archlinux_pkg_gpsd/gpsd-3.18-2-x86_64.pkg.tar.xz
```

Note: you don't actually need to start the `gpsd` service, but only have a compatible `libgps` installed.

#### Calls started from Firefox interrupted after a few minutes or audio dropping out

It might be related to resource limits set by Firefox and inherited by the Citrix processes. You can check that by running `$ prlimit --rttime --pid=$(pgrep HdxRtcEngine)` while a session is running. If the soft or hard limits show anything different than unlimited (default on most systems) you might have to run `# prlimit --rttime=unlimited --pid=$(pgrep HdxRtcEngine)` to fix that. Note that limits are reset when you close and reopen a session so you'll have to set them every time.

Alternatively you can just start your session from [chromium](https://archlinux.org/packages/?name=chromium) or other Chromium based browsers.

#### Echo Cancellation

If Microsoft Teams configures auto gain control and noise suppression options, Citrix-redirected Microsoft Teams honors the values as configured. Otherwise, these options are enabled by default. However, starting from Citrix Workspace app 2104, the echo cancellation option is disabled by default. This can cause issues with other participants hearing themselves echoed into the call which can't be reproduced with the "test call" feature.

You can re-enable echo cancellation, gain control, and noise suppression on the client side. Despite no other files for the software living there, `/var/.config/citrix/hdx_rtc_engine` is still the correct directory in which to create the config file.

```
$ mkdir -p /var/.config/citrix/hdx_rtc_engine
```

`$ vim /var/.config/citrix/hdx_rtc_engine/config.json`
```
{
  "EnableAEC":1,
  "EnableAGC":1,
  "EnableNS":1
}
```

To ensure the change took effect, check the `webrpc.log`:

`$ grep getUserMedia /tmp/hdxrtcengine/Tue_Jan__6_11_30_29_2026/webrpc.log`
```
[043.733] Jan 06 11:31:13.301 webrtcapi[140006001735360].NavigatorUserMedia Info: getUserMedia. audio constraints, aec=1, agc=1, ns=1
```

Note that the values are correct, 1 for on, 0 for off

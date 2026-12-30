---
title: "Pulse Connect Secure"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Pulse_Connect_Secure"
license: "GFDL-1.3-or-later"
categories: ["VPN providers"]
revision: 886509
updated: "2026-10-01"
---

# Pulse Connect Secure

[Pulse Connect Secure](https://www.pulsesecure.net/connect-secure) (PCS), previously known as Juniper SSL VPN, is a commercial VPN solution targeted at businesses.

## Installation

### AUR

[Install](Help/Reading.md#installation-of-packages) the [pulse-secure](https://aur.archlinux.org/packages/pulse-secure/) (AUR) package and [start/enable](Help/Reading.md#control-of-systemd-units) `pulsesecure.service`.

To connect via the command line, run the command:

```
$ /opt/pulsesecure/bin/pulselauncher [-U signinUrl] [-r realm] [-l role] [-c cert] [-u username] [-p password]
```

Note that the login URL is different from the URL used in browsers. Check "Note regarding Server/URL" section below.

To use the `pulseUi` GUI client you need to additionally install [webkit2gtk](https://aur.archlinux.org/packages/webkit2gtk/) (AUR) and [gtkmm3](https://archlinux.org/packages/?name=gtkmm3). In the GUI client, the URL should be same as that used in browsers.

> **Note:**
> - The pulse-secure VPN only functions properly when using [NetworkManager](NetworkManager.md). Additionally, DNS lookups will not work properly when using a separate [Domain name resolution](Domain_name_resolution.md) service. If you disable a separate DNS service to switch back to [NetworkManager#DNS management](NetworkManager/configuration.md#dns-management), you may additionally need to remove `/etc/resolv.conf` to have NetworkManager correctly detect that it should manage DNS.
> - By default the directory that the GUI stores the connections does not exist and it cannot find the system certificates to verify hosts. Run the following commands to resolve these issues:
> ```
> # mkdir -p /var/lib/pulsesecure/pulse
> # mkdir -p /etc/pki/ca-trust/extracted/openssl
> # ln -s /etc/ca-certificates/extracted/ca-bundle.trust.crt /etc/pki/ca-trust/extracted/openssl/ca-bundle.trust.crt
> ```
> - If the installation of chromium embedded framework in the GUI client gets stuck, it can be installed using
> ```
> # sudo /opt/pulsesecure/bin/setup_cef.sh install
> ```

### OpenConnect

The [OpenConnect](OpenConnect.md) VPN client also supports Pulse Connect Secure, however Host Checker support (required by some Pulse servers) is [not yet implemented](https://www.infradead.org/openconnect/pulse.html) at the time of this writing (Spring 2022). See the [initial announcement](https://lists.infradead.org/pipermail/openconnect-devel/2015-January/002628.html) for more details.

To use, install [openconnect](https://archlinux.org/packages/?name=openconnect). If your Juniper VPN setup does not require any input after connecting you can use this command in order to connect

```
# openconnect --protocol=pulse https://vpn.example.com/
```

If you want [NetworkManager](NetworkManager.md) support, install [networkmanager-openconnect](https://archlinux.org/packages/?name=networkmanager-openconnect), or try the latest git version. The VPN connection can be created through the GUI or by using this command:

```
$ nmcli con add type vpn con-name "Connection Name" ifname "*" vpn-type openconnect -- vpn.data "gateway=vpn.example.com,protocol=nc"
```

## Third-party scripts

### MSJNC

The [Mad Scientist's "msjnc" script](http://mad-scientist.us/juniper.html) requires [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib), then [install](Help/Reading.md#installation-of-packages) [lib32-zlib](https://archlinux.org/packages/?name=lib32-zlib), [net-tools](https://archlinux.org/packages/?name=net-tools), [glib-perl](https://archlinux.org/packages/?name=glib-perl), [perl-libwww](https://archlinux.org/packages/?name=perl-libwww) and [gtk2-perl](https://aur.archlinux.org/packages/gtk2-perl/) (AUR).

Access the Juniper VPN website you need to use. Log in and allow the installation to attempt and fail (due to non-32 bit Java). You should get an error similar to the following:

```
Setup failed.
Please install 32 bit Java and update alternatives links using update-alternatives command.
For more details, refer KB article KB25230
```

You should now have the file `~/.juniper_networks/ncLinuxApp.jar` present.

However, if `ncLinuxApp.jar` is not downloaded, fetch it manually - see the following example URL: [`https://server/dana-cached/nc/ncLinuxApp.jar`](https://server/dana-cached/nc/ncLinuxApp.jar) (note: you need to log in first).

Then download the [msjnc](https://raw.github.com/madscientist/msjnc/master/msjnc) script, make it executable, and put it in your `PATH`.

#### Automatic installation of ncsvc using msjnc

The first time you launch *msjnc* (before *ncsvc* is installed), it will extract `ncLinuxApp.jar` and prompt for your password in order to install the service. This requires *sudo* to be configured to allow all commands to your user.

After the service is installed to `~/.juniper_networks/network_connect/ncsvc` with suid, create a profile and connect.

#### Manual installation of msjnc

Create these directories:

```
$ mkdir -p ~/.juniper_networks/network_connect
$ mkdir -p ~/.juniper_networks/tmp
```

Extract the software:

```
$ unzip ~/.juniper_networks/ncLinuxApp.jar -d ~/.juniper_networks/tmp
```

Copy `NC.jar` to the `network_connect` directory:

```
$ cp ~/.juniper_networks/tmp/NC.jar ~/.juniper_networks/network_connect
```

Install the service:

```
$ sh ~/.juniper_networks/tmp/installNC.sh ~/.juniper_networks/network_connect
```

Launch *msjnc*, create a profile, and connect.

#### Note regarding Server/URL

For the Server/URL, you may have to provide the URL that processes the login form rather than the login page itself. As an example, one company's login form is on `/dana-na/auth/url_0/welcome.cgi` but the form is actually processed by `/dana-na/auth/url_0/login.cgi`. You may have to inspect the html of the login page to find the form's action attribute.

### JVPN

The [JVPN Perl script](https://github.com/samm-git/jvpn) establishes a Juniper VPN connection and supports the following features:

- Connection using Host Checker.
- Automatic download of the required Juniper java and daemon files (ncsvc) when run as root.

#### Installation

[Install](Help/Reading.md#installation-of-packages) the perl dependencies [perl-term-readkey](https://archlinux.org/packages/?name=perl-term-readkey) and [perl-lwp-protocol-https](https://archlinux.org/packages/?name=perl-lwp-protocol-https). Once you have done so, you must choose whether to run *jvpn* as root (easiest method) or as a regular user and run the steps below accordingly.

#### Running as root

Run the command:

```
# curl -L https://github.com/samm-git/jvpn/archive/v0.7.0.tar.gz | tar xz
```

The command creates a file `jvpn-0.7.0` in current directory.

Finally, start the script with:

```
# ./jvpn.pl
```

On first run, the script will download all the necessary files

#### Running as a regular user

Use your web browser (no need for 32-bit Java) to connect to the VPN website and download the appropriate software. The files downloaded will be located in `~/.juniper_networks/network_connect/` (even if the VPN connection actually fails).

This step is considered more complex because you have to have a functional Java plugin in your browser (configured with appropriate security settings). During installation of Network Connect, the browser will request a root password to set the setuid flag on *ncsvc* (Juniper daemon).

Then install *jvpn* into the folder by executing the following:

```
$ cd ~/.juniper_networks/network_connect
$ curl -L https://github.com/samm-git/jvpn/archive/v0.7.0.tar.gz | tar xz --strip-components=1
```

Next, edit `jvpn.ini` (directions are included in the file).

Finally, start the script with the following:

```
$ cd ~/.juniper_networks/network_connect
$ ./jvpn.pl
```

## Workarounds

> **The factual accuracy of this article or section is disputed.** **Reason:** All of these workarounds are poor quality, outdated (mentioning "Firefox 5 and higher", Firefox 5 was released in 2011) and potentially problematic. These need to be reviewed and then either fixed or removed. (Discuss in [Talk:Pulse Connect Secure](https://wiki.archlinux.org/title/Talk:Pulse_Connect_Secure))

### 64-bit Java (workaround 1)

> **Warning:** These steps are **not recommended**. Updating your JRE will break this workaround and you will have to repeat these steps.

1\) Install [bin32-jre](https://aur.archlinux.org/packages/bin32-jre/) (AUR). Make sure the PKGBUILD installs it to `/opt/bin32-jre`, rather than `/opt/java`, where it will conflict with the 64-bit JRE.

2\) Install [jre](https://aur.archlinux.org/packages/jre/) (AUR).

3\) Move the java binary to `java.orig`:

```
# mv /opt/java/jre/bin/java /opt/java/jre/bin/java.orig
```

4\) Create a bash script `java` and make it executable:

```
# touch /opt/java/jre/bin/java
# chmod 755 /opt/java/jre/bin/java
```

5\) Finally, edit the bash script as per the below:

`/opt/java/jre/bin/java`
```
#!/bin/bash
if [ $3x = "NCx" ]
then
    /opt/bin32-jre/jre/bin/java "$@"
else
    /opt/java/jre/bin/java.orig "$@"
fi
```

### 64-bit Java (workaround 2)

> **Warning:** Installing non-packaged versions of Java and symlinking libraries into arbitrary locations is **not recommended**.

Another approach is to install an alternative version of Java and link the Java plugin for Firefox manually - this avoids the necessity of using a *chroot* environment. Follow the instructions below:

1. [install](Help/Reading.md#installation-of-packages) [xterm](https://archlinux.org/packages/?name=xterm).
2. Install a custom 64-bit Java environment from [java.com](https://www.java.com/en/download). Select the Linux x64 version. Once you have decided upon a location for the installation, extract the binary into that location and then mark it executable. Finally, run the binary to install Java.
3. Install a custom 32-bit Java environment, also from [java.com](https://www.java.com/en/download) but this time, select the Linux (self-extracting) option. Extract the new binary to the same location created above, mark it executable, and run the binary. It will ask you whether you want to replace the files to 32 bit: **Type "A" to overwrite all the 64-bit files with the 32-bit ones.**
4. Finally, link the library into the required location. The relevant library for Firefox is `libnpjp2.so`. To link it, use the following command `ln -s location-of-custom-java-installation/lib/amd64/libnpjp2.so /usr/lib/mozilla/plugins/libnpjp2.so`.

> **Note:** Firefox 5 and higher check `/usr/lib/mozilla/plugins` for plugins instead of `~/.mozilla/plugins` which was used in previous versions.

For more information, see the following guide from [Southern Illinois University](https://web.archive.org/web/20120114155121/http://wireless.siu.edu:80/install-ubuntu-64.htm).

## Troubleshooting

### Login succeeds but Network Connect will not launch

1. Firstly, verify your Java installation.
2. Then navigate to `~/.juniper_networks/network_connect`.
3. Check that `ncsvc` is setuid root. Fix it if not.
4. Run `ldd ncsvc` and see if there are any missing libraries.
5. Follow the instructions from the [Juniper forum](https://web.archive.org/web/20171219122141/http://www.juniperforum.com/index.php/topic,2043.0.html) to run it from command line. Use the `-L 5` switch to log everything and use *strace* as root. Also try consulting `ncsvc.log` for any possible errors.

### Network Connect launched but the VPN does not work

Run `ip route` to to check if the route is present. Network connect has a diagnosis tool in the GUI. You can also checks the logs (also available in the GUI).

Other cause for VPN not working can lie in DNS settings. Check whether they really are set (usually in /etc/resolv.conf) and that DNS cache does not intervene (stop systemd-resolved service if running).

> **The factual accuracy of this article or section is disputed.** **Reason:** The information in the note below was added in 2007. Is this still an issue in 2017? (Discuss in [Talk:Pulse Connect Secure](https://wiki.archlinux.org/title/Talk:Pulse_Connect_Secure))

> **This article or section needs expansion.** **Reason:** Please provide a link to the bug report on Red Hat Bugzilla. (Discuss in [Talk:Pulse Connect Secure](https://wiki.archlinux.org/title/Talk:Pulse_Connect_Secure))

> **Note:** `/etc/resolv.conf` will periodically get overwritten by DHCPCD so your VPN will stop working eventually. If that happens, just restart Network Connect. You might also wish to save your `/etc/resolv.conf` file so that your VPN settings can be easily restored. As of 2007, there is no known solution to the problem but there is a bug report on Red Hat Bugzilla.

### Network Connect launched and a configuration error message is displayed

Check that you have [net-tools](https://archlinux.org/packages/?name=net-tools) installed.

### ncapp.error Failed to connect/authenticate with IVE.

In some cases, the policy will not permit a connection initiated from the command line. Instead, you have to install both [bin32-jre](https://aur.archlinux.org/packages/bin32-jre/) (AUR) and [bin32-firefox-bin](https://aur.archlinux.org/packages/bin32-firefox-bin/) (AUR) and authenticate through the browser.[\[1\]](https://web.archive.org/web/20230118052859/https://ubuntuforums.org/showthread.php?t=232607&page=50&p=12127450#post12127450)

### Unauthorized new route has been added, disconnecting

When using the [pulse-secure](https://aur.archlinux.org/packages/pulse-secure/) (AUR) client, VPN may not work with [connman](https://archlinux.org/packages/?name=connman) due to conflicting routing table strategies. Check `~/.pulse_secure/pulse/pulsesvc.log` for such messages:

```
rmon.error Unauthorized new route to x.x.x.x/y.y.y.y has been added (conflicts with our route to z.z.z.z), disconnecting (routemon.cpp:598)
```

If this is the case, using [NetworkManager](NetworkManager.md) instead can fix the issue.

### After login, pulseUi displays 'Compliance: Security policies not met'

It seems that `pulseUi` uses [NetworkManager](NetworkManager.md) internally while verifying connection in some cases. If this is the case, install [NetworkManager](NetworkManager.md) and start `NetworkManager.sevice`.

### pulseUi does not remember connections

If pulseUI keeps forgetting your connections, make sure the directory `/var/lib/pulsesecure/pulse/` exists. If it does not:

```
# mkdir -p /var/lib/pulsesecure/pulse/
```

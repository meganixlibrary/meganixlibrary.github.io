---
title: "Upside Down Ternet"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Upside_Down_Ternet"
license: "GFDL-1.3-or-later"
categories: ["Proxy servers"]
revision: 881420
updated: "2026-07-13"
---

# Upside Down Ternet

This article explains how to create a transparent [Squid](Squid.md) proxy server using [imagemagick](https://archlinux.org/packages/?name=imagemagick)'s mogrify to flip the images upside down.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [squid](https://archlinux.org/packages/?name=squid), [apache](https://archlinux.org/packages/?name=apache), [wget](https://archlinux.org/packages/?name=wget) and [imagemagick](https://archlinux.org/packages/?name=imagemagick) packages.

## Configuration

[Create](Help/Reading.md#append-add-create-edit) `flip.pl`, place it in your `/usr/local/bin` folder and make it [executable](Help/Reading.md#make-executable):

`/usr/local/bin/flip.pl`
```
#!/usr/bin/perl
$|=1;
$count = 0;
$pid = $$;
while (<>) {
       @splitted = split / /;
       chomp;
       if (/(.*\.jpg)/i) {
               $url = $1;
               system("/usr/bin/wget", "-q", "-O","/srv/http/images/$pid-$count.jpg", "$url");
               system("/usr/bin/mogrify", "-flip","/srv/http/images/$pid-$count.jpg");
               print "http://127.0.0.1/images/$pid-$count.jpg\n";
       }
       elsif (/(.*\.gif)/i) {
               $url = $1;
               system("/usr/bin/wget", "-q", "-O","/srv/http/images/$pid-$count.gif", "$url");
               system("/usr/bin/mogrify", "-flip","/srv/http/images/$pid-$count.gif");
               print "http://127.0.0.1/images/$pid-$count.gif\n";
       }
       elsif (/(.*\.png)/i) {
               $url = $1;
               system("/usr/bin/wget", "-q", "-O","/srv/http/images/$pid-$count.png", "$url");
               system("/usr/bin/mogrify", "-flip","/srv/http/images/$pid-$count.png");
               print "http://127.0.0.1/images/$pid-$count.png\n";
       }
       else {
               print "$splitted[0]\n";
       }
       $count++;
}
```

Next, while not necessary, does clean up the Squid configuration file a lot making it easier on the eyes

```
# sed -i "/^#/d;/^ *$/d" /etc/squid/squid.conf
```

Now, edit your squid.conf file and append this to the bottom

`squid.conf`
```
url_rewrite_program /usr/local/bin/flip.pl
```

Also find the line for `http_port` and make it now read

`squid.conf`
```
http_port 3128 intercept
```

Finally, we have to create the folders for the images to be flipped in and set their permissions

*The directory where the images are to be stored must be owned by the proxy user.*

```
# mkdir /srv/http/images
# chown proxy:proxy /srv/http/images
# chmod 755 /srv/http/images
```

Finally, add the http user to the proxy group

```
# usermod -aG proxy http
```

Verify that the http user is a member of the proxy group

```
# groups http
```

or

```
# id -Gn http
```

### Router setup

You will need to edit the [firewall](Category/Firewalls.md) on your router or gateway to redirect HTTP traffic to your proxy.

## Starting

[Start/enable](Help/Reading.md#control-of-systemd-units) `httpd.service` and `squid.service`.

## See also

- [Original Upside-Down-Ternet](http://www.ex-parrot.com/pete/upside-down-ternet.html)
- [Ubuntu HowTo](https://help.ubuntu.com/community/Upside-Down-TernetHowTo)
- [Transparent Proxy with DD-WRT](https://www.dd-wrt.com/wiki/index.php/Squid_Transparent_Proxy)
- [Upside-Down-Ternet XKCD](https://xkcd.com/341/)

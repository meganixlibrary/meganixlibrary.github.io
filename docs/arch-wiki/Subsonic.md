---
title: "Subsonic"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Subsonic"
license: "GFDL-1.3-or-later"
categories: ["Music", "Media servers"]
revision: 877523
updated: "2026-06-01"
---

# Subsonic

[Subsonic](https://www.subsonic.org/pages/index.jsp) was a music server that let you store your music on one machine and play it from other machines, cell phones, via a web interface, or various other applications. It is no longer maintained. However, a maintained fork ([airsonic-advanced-git](https://aur.archlinux.org/packages/airsonic-advanced-git/) (AUR)) exists.

## Installation

The old, unmaintained version of [subsonic](https://aur.archlinux.org/packages/subsonic/) (AUR) is still available. In addition, as of version 6, the software was not open source. Hence it is recommended for users to instead [install](Help/Reading.md#installation-of-packages) the open-source fork [airsonic-advanced-git](https://aur.archlinux.org/packages/airsonic-advanced-git/) (AUR).

## Configuration

After performing any configuration, remember to [restart](Help/Reading.md#control-of-systemd-units) `subsonic.service`.

### Install transcoders

By default, Subsonic uses FFmpeg to transcode videos and songs to an appropriate format and bitrate on-the-fly. After installation, you can change these defaults so that, for example, Subsonic will transcode FLAC files using FLAC and LAME instead of FFmpeg. You should therefore [install](Help/Reading.md#installation-of-packages) the [ffmpeg](https://archlinux.org/packages/?name=ffmpeg), and you may also want to install [flac](https://archlinux.org/packages/?name=flac) and [lame](https://archlinux.org/packages/?name=lame).

For security reasons, Subsonic will not search the system for any transcoders. Instead, the user must create symlinks to the transcoders in the `/var/lib/subsonic/transcode` folder. Create the symlinks like so:

```
$ cd /var/lib/subsonic/transcode
# for transcoder in ffmpeg flac lame; do ln -s "$(which $transcoder)"; done
```

### HTTPS Setup

#### With Subsonic

To enable HTTPS browsing and streaming, edit `/var/lib/subsonic/subsonic.sh` and change the port from 0 to 8443:

`/var/lib/subsonic/subsonic.sh`
```
SUBSONIC_HTTPS_PORT=8443
```

> **Note:** port 8443 seems hard-coded somewhere. When attempting to change it to port 8080 it will automatically redirect the browser to port 8443 after manually accepting the invalid HTTPS certificate. You will still be able to re-navigate to port 8080 after the warning page and have it work on that port.

#### With nginx

If you already have multiple web services running, it might be easier to use a single SSL configuration everywhere. The following nginx configuration runs Subsonic under `https://example.com/subsonic`:

```
server {
    listen              443 default ssl;
    server_name         example.com;
    ssl_certificate     cert.pem
    ssl_certificate_key key.pem

    location /subsonic {
      proxy_set_header X-Real-IP         $remote_addr;
      proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
      proxy_set_header X-Forwarded-Proto https;
      proxy_set_header Host              $http_host;
      proxy_max_temp_file_size           0;
      proxy_pass                         http://127.0.0.1:4040;
      proxy_redirect                     http:// https://;
    }
}
```

To run Subsonic under a different path, you have to set the following options:

`/var/lib/subsonic/subsonic.sh`
```
SUBSONIC_CONTEXT_PATH=/subsonic
SUBSONIC_HOST=127.0.0.1
SUBSONIC_PORT=4040
SUBSONIC_HTTPS_PORT=0
```

#### With lighttpd

The following configuration makes lighttpd accept HTTPS connections and proxies them to localhost. An advantage of this approach is that Subsonic does not need to be aware of SSL settings, and it can be left with default settings. This configuration is also designed to play well with the case where lighttpd is hosting multiple sites at a single IP address.

`/etc/lighttpd.conf`
```
# Documentation at: https://redmine.lighttpd.net/projects/lighttpd/wiki/Docs
# Check for errors: lighttpd -t -f /path/to/config
server.modules += ("mod_proxy", "mod_redirect")
server.username       =  "http"
server.groupname      =  "http"
server.pid-file       =  "/var/run/lighttpd.pid"
server.errorlog       =  "/var/log/lighttpd/error.log"
server.document-root  = "/srv/http/"
index-file.names = ("index.html")
mimetype.assign = (
    ".avi"       =>  "video/x-msvideo",
    ".css"       =>  "text/css",
    ".html"      =>  "text/html",
    ".jpg"       =>  "image/jpeg",
    ".log"        =>  "text/plain",
    ".markdown"  =>  "text/plain",
    ".md"        =>  "text/plain",  # markdown
    ".mkv"       =>  "video/x-matroska",
    ".mp4"       =>  "video/mp4",
    ".nfo"        =>  "text/plain",
    ".png"       =>  "image/png",
    ".rc"        =>  "text/plain",
    ".rst"       =>  "text/plain",  # reStructuredText
    ".svg"       =>  "image/svg+xml",
    ".txt"       =>  "text/plain",
    ".xml"       =>  "application/xml",
    ""           =>  "application/octet-stream"
)

$SERVER["socket"] == ":80" {
    $HTTP["host"] == "subsonic.example.com" {
        url.redirect = ("^/(.*)" => "https://subsonic.example.com/$1")
    }
}

$SERVER["socket"] == ":443" {
    # A default ssl.pemfile is required. It can be overridden in specific host
    # blocks. It *may* also be possible to override ssl.ca-file, but this has
    # not been tested.
    ssl.engine  = "enable"
    ssl.use-sslv3 = "disable"
    ssl.ca-file = "/etc/lighttpd/ssl/GandiStandardSSLCA2.pem"
    ssl.pemfile = "/etc/lighttpd/ssl/subsonic.example.com.pem"

    $HTTP["host"] == "subsonic.example.com" {
        ssl.pemfile = "/etc/lighttpd/ssl/subsonic.example.com.pem"
        proxy.server = (
            # This proxying is completely transparent to clients. We load
            # balance requests for this path or extension...
            "" => (
                # ... among the following servers. The string naming each server
                # is just a label, and it has little functional impact. (It
                # might affect log file output?)
                ("host" => "127.0.0.1", "port" => 4040)
            )
        )
    }
}
```

## Troubleshooting

### FLAC playback

The FFmpeg transcoder does not handle FLAC files well, and clients will often fail to play the resultant streams. Using FLAC and LAME instead of FFmpeg may solve this issue. This workaround requires that the FLAC and LAME transcoders have been installed, as explained in [#Install transcoders](Subsonic.md#install-transcoders).

Start Subsonic and go to *settings > transcoding*. Ensure that the default FFmpeg transcoder does not get used on *.flac* files, then add a new entry. You will end up with something like this:

| Name | Convert from | Convert to | Step 1 | Step 2 |
|---|---|---|---|---|
| mp3 default | ... NOT flac ... | mp3 | ffmpeg ... |  |
| mp3 flac | flac | mp3 | flac --silent --decode --stdout %s | lame --silent -h -b %b - |

### Accessing the database

Subsonic stores all its data inside a [HyperSQL](http://hsqldb.org/) database in `/var/lib/subsonic/db`. You can access it with a simple web interface by going to <http://localhost:4040/db.view> (replace with your Subsonic URL).

You can also use the SQLTool command-line tool from the HyperSQL distribution, found in [hsqldb2-java](https://aur.archlinux.org/packages/hsqldb2-java/) (AUR).

> **Warning:** This tool cannot be run concurrently with your Subsonic instance and *severely corrupt* your database if misused, since newer versions of SqlTool automatically try to upgrade the database to a version that Subsonic does not support. The following assumes that you have a copy of the database in the `db.copy` directory.

This command can be run interactively without other arguments :

```
$ java -jar /usr/share/java/sqltool.jar --inlineRc=url=jdbc:hsqldb:file:db.copy/libresonic,user=sa,password=
SqlTool v. 5337.
JDBC Connection established to a HSQL Database Engine v. 2.3.3 database
...
sql>
```

It can also run commands non-interactively. This command exports all the contents in the `MEDIA_FILE` table :

```
$ java -jar /usr/share/java/sqltool.jar --inlineRc=url=jdbc:hsqldb:file:db.copy/libresonic,user=sa,password= - <<< '\xq MEDIA_FILE'
8074 row(s) fetched from database.
Wrote 3252295 characters to file 'MEDIA_FILE.csv'.
```

This command exports the whole database as a SQL file :

```
$ java -jar /usr/share/java/sqltool.jar --inlineRc=url=jdbc:hsqldb:file:db.copy/libresonic,user=sa,password= - <<< "backup database to 'backup.tar' script not compressed;"
1 / 1 subsonic.script...
```

## Subsonic-compatible servers

### Libresonic/Airsonic

Subsonic was subsequently forked as Libresonic. This was also open-source, but had removed the paid-licence checks, hence was also free [as in free beer](https://en.wikipedia.org/wiki/Free_as_in_free_beer). However neither Subsonic nor Libresonic are maintained. The current fork continues with the name [Airsonic-Advanced](https://github.com/airsonic-advanced/airsonic-advanced).

### Madsonic

[madsonic](https://aur.archlinux.org/packages/madsonic/) (AUR) is a (non-free) fork of Subsonic with extra features.

Once you start the server, pay close attention to the Transcoding options, as you will probably have to change the command from "Audioffmpeg" to "ffmpeg".

### Gonic

[gonic](https://aur.archlinux.org/packages/gonic/) (AUR) is a lightweight music streaming server which implements the Subsonic API

### Navidrome

[navidrome](https://archlinux.org/packages/?name=navidrome) is also a modern and good alternative music server which implements the Subsonic API. It is written in Go and it works on a variety of platforms including Raspberry PIs [\[1\]](https://www.navidrome.org/).

## Clients

### Feishin

[feishin](https://archlinux.org/packages/?name=feishin) (previously maintained as [sonixd](https://aur.archlinux.org/packages/sonixd/) (AUR)) is a cross platform, desktop Subsonic API client player

### Strawberry Music Player

[strawberry](https://archlinux.org/packages/?name=strawberry) has the ability to playback music from Subsonic API servers

### Sublime Music

[sublime-music](https://aur.archlinux.org/packages/sublime-music/) (AUR) is a native, graphical Subsonic client.

### stmps

[stmps-git](https://aur.archlinux.org/packages/stmps-git/) (AUR) is a Subsonic client for the terminal.

### ostui

[ostui](https://aur.archlinux.org/packages/ostui/) (AUR) is a TUI client for Subsonic, forked from stmps

## See also

- [Official web site](https://www.subsonic.org)

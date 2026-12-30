---
title: "Gerbera"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gerbera"
license: "GFDL-1.3-or-later"
categories: ["Media servers"]
revision: 872231
updated: "2026-04-26"
---

# Gerbera

**Related articles**

- [Streaming media](List_of_applications/Multimedia/media-servers.md)

[Gerbera](https://gerbera.io/) is an open source UPnP media server with a web interface. It allows you to stream your digital media through your home network and listen to/watch it on a variety of UPnP compatible devices. It is a fork of the now-defunct MediaTomb.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [gerbera](https://archlinux.org/packages/?name=gerbera) package.

By default, Gerbera sets up its own sqlite database. Alternatively, to use it with an external [MariaDB](MariaDB.md) server, uncomment the line containing `WITH_MYSQL` prior to building and see [the official documentation](https://docs.gerbera.io/en/stable/run.html#using-mysql-database) for more information.

## Configuration

Gerbera may be configured and run per-user or as a system-wide daemon.

### Per-user

To create the configuration file for the current user:

```
$ mkdir -p ~/.config/gerbera
$ gerbera --create-config > ~/.config/gerbera/config.xml
```

Then run *gerbera* to start it.

### System-wide

The system-wide configuration file should be created by the gerbera user:

```
[gerbera]$ gerbera --create-config > /etc/gerbera/config.xml
```

Then [start/enable](Help/Reading.md#control-of-systemd-units) `gerbera.service` to start the daemon.

## Usage

The daemon listens on port `50500` by default. To access the web interface and begin importing media, navigate to <http://localhost:50500/> in your favorite browser.

If running a per-user instance, the default port is `49152`. However, it is possible that the port will change upon server restart. The URL for the web interface is output during startup. Users may also specify the port manually:

```
$ gerbera -p 50500
```

### Hiding full paths from media players

> **This article or section is out of date.** **Reason:** This was written for MediaTomb. Does it still work for Gerbera? (Discuss in [Talk:Gerbera](https://wiki.archlinux.org/title/Talk:Gerbera))

By default, full directory paths will be shown on devices when they are browsing through folders.

For example, if you add the directory `/media/my_media/video_data/videos/movies`, anyone connecting will have to navigate to the 'movies' directory from the root.

To hide all of that and only show the directory added, you can change the import script.

For example, this script will automatically truncate the whole directory structure specified in the variable video_root. Any directories added directly under the video root path will show up on UPnP devices starting from the that folder rather than `/`.

```
function addVideo(obj)
{
   var video_root = "/media/main_core/Server_Core_Folder/FTP_Services/Media/";

   var absolute_path = obj.location;

   var relative_path = absolute_path;

   if(absolute_path.indexOf(video_root) == 0)
      relative_path = absolute_path.replace(video_root, "")

  var chain = new Array();

  var pathSplit = relative_path.split("/");

  for(var i = 0; i < pathSplit.length - 1; i++) 
      chain.push(pathSplit[i]);

  addCdsObject(obj, createContainerChain(chain));
}
```

To also hide the default PC Directory folder from UPnP device directory listings, add the following directly under the server node of your `config.xml` file.

```
<pc-directory upnp-hide="yes"/>
```

### Playstation 3 Support

> **This article or section is out of date.** **Reason:** This was written for MediaTomb. Does it still work for Gerbera? (Discuss in [Talk:Gerbera](https://wiki.archlinux.org/title/Talk:Gerbera))

The following notes assume MediaTomb is running as a system-wide daemon. For a per-user install, the locations of the configuration file will be different (see above).

For PlayStation 3 support, users must set `<protocolInfo extend="yes"/>`. An "avi" mimetype mapping should also be uncommented for DivX support.

`/var/lib/mediatomb/.mediatomb/config.xml`
```
...

<protocolInfo extend="yes"/>

...

<map from="avi" to="video/divx"/>

...
```

When importing media to the database, MediaTomb will create a virtual container layout as defined by the `<virtual-layout type="...">` option. That is, media will be organized according to metadata (album, artist, etc.) through creation of virtual database objects. If your media is already organized on the file system, you may disable this feature to significantly improve import performance:

`/var/lib/mediatomb/.mediatomb/config.xml`
```
...

<virtual-layout type="disabled"/>

...
```

Users may customize the import script to fine-tune the virtual layout. The [Scripting](http://mediatomb.cc/dokuwiki/scripting:scripting) section of the MediaTomb wiki provides several examples. Starting with the built-in script available at `/usr/share/mediatomb/js/import.js`:

```
$ cp /usr/share/mediatomb/js/import.js /var/lib/mediatomb/.mediatomb/
```

... and edit `/var/lib/mediatomb/.mediatomb/import.js` as desired. To utilize the customized script, users must set `<virtual-layout type="js">` and specify the script's location.

`/var/lib/mediatomb/.mediatomb/config.xml`
```
...

<virtual-layout type="js">
  <import-script>/var/lib/mediatomb/.mediatomb/import.js</import-script>
</virtual-layout>

...
```

You may have to specify a network interface before MediaTomb will be recognized:

`/var/lib/mediatomb/.mediatomb/config.xml`
```
<server>
...
  <interface>network interface</interface>
...
</server>
```

After configuring MediaTomb to your liking, [restart](Help/Reading.md#control-of-systemd-units) `mediatomb.service`.

## Troubleshooting

### Gerbera does not provide content even though it is added in the webfrontend

Be aware of the fact that the user Gerbera runs under, has to have read rights on the files that are added to be able to provide them.

So if Gerbera runs under the user 'gerbera' the (video-)files either have to be owned by the user 'gerbera' and need to be readable or the files and the user 'gerbera' have to belong to the same group with the file being readable ('gerbera' has to be in the group to which the file belongs (the file then needs the read rights for the group to be set)).

### The Client loses connection after 30 Minutes

Apparently this is related to SSNP message only being sent once which results in the Client dropping its connection in 30 minutes since it thinks the server is gone.

In the `config.xml` add the alive tag:

```
<alive>180</alive>
```

Default is `180`. See <https://docs.gerbera.io/en/stable/config-server.html#alive>.

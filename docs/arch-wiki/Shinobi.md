---
title: "Shinobi"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Shinobi"
license: "GFDL-1.3-or-later"
categories: ["Surveillance", "Web applications"]
revision: 787449
updated: "2023-09-11"
---

# Shinobi

**Related articles**

- [Webcam setup](Webcam_setup.md)
- [Zoneminder](ZoneMinder.md)

[Shinobi](https://shinobi.video/) is a modern, Open Source NVR (Network Video Recorder) written in Node.js. For personal or educational use, the Pro version does not require a license key. See [upstream documentation](https://hub.shinobi.video/articles/view/QDD2cqvbTekzhar) if the intended use is for commercial purposes.

> **Note:** Cameras supporting h.265 cannot be viewed in browsers on the Shinobi Dashboard. Recording (copy video) will still work but if the intention is to use a browser to view, this is not possible. One can use the mobile app to view these streams.

## Installation

[Install](Help/Reading.md#installation-of-packages) [shinobi-git](https://aur.archlinux.org/packages/shinobi-git/) (AUR).

> **Note:** Shinobi will be running as a non-privileged user not as root which is how upstream expects `node` to run. A few limitation are imposed as a result:
> 1. Installation of plugins from the webUI will not work. Manually start the server as root if these are needed.
> 2. The restart feature from the webUI will not work since `pm2` is not being used.
> 3. Binding to ports \<1000 will not work, as only root can do so. This is only relevant if using FTP or SMTP to receive motion/object detection. See [#Motion/object detection from within the camera](Shinobi.md#motionobject-detection-from-within-the-camera) for a several work around options.

## Configuration

### Install and set up the MariaDB server

Refer to [MariaDB#Installation](MariaDB.md#installation) for initial setup, then use the following commands to create a database for Shinobi:

```
# mysql
> CREATE DATABASE ccio; flush privileges; \q
```

Create Shinobi's user `majesticflame` and grant it all privileges to the new database:

```
# mysql < /usr/share/shinobi/sql/user.sql
```

> **Note:** [shinobi-git](https://aur.archlinux.org/packages/shinobi-git/) (AUR) depends on [mariadb](https://archlinux.org/packages/?name=mariadb), so MariaDB will be installed on the same server as Shinobi. However if you installed Shinobi manually or without the [mariadb](https://archlinux.org/packages/?name=mariadb) dependency with MariaDB installed on a separate server, then you will need to copy and modify `/usr/share/shinobi/sql/user.sql` as needed if, for example, your LAN IP is **192.168.9.100**.
> ```
> $ sed 's/127.0.0.1/192.168.9.100/g' < /usr/share/shinobi/sql/user.sql > /tmp/user.sql
> ```
>
> Then copy the file to your MariaDB server with [scp](SCP_and_SFTP.md#general-usage) or any other mechanism then running the modified sql file:
> ```
> # mysql < /tmp/user.sql
> ```

Finally populate the database with tables:

```
# mysql ccio < /usr/share/shinobi/sql/framework.sql
```

### Setup Shinobi

> **Note:** If MariaDB is on a separate server, edit `/etc/shinobi/conf.json` and replace **127.0.0.1** under `db.host`.

Customize `/etc/shinobi/conf.json` as desired.

Optionally setup the mail section accordingly as well as replacing the cron key with something random as indicated in the comments.

Optionally change the super admin password by editing `/etc/shinobi/super.json` and replacing the value for "pass" with an md5sum hashed password. Generate one like this:

```
$ echo -n PASSWORD | md5sum
```

[Start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) shinobi with the `shinobi.target` unit. `shinobi.target` will start/stop `shinobi-camera.service` and `shinobi-cron.service`. Browse to <http://localhost:8080/super> to perform initial setup including creating a user/users. See the official [configure guide](https://shinobi.video/docs/configure) for a walk-through. Once finished, browse to <http://localhost:8080> and log in as the non-admin user.

> **Note:** Replace **localhost** with a LAN IP if on a separate computer and replace **127.0.0.1** under `ip` in `/etc/shinobi/conf.json`.

## Android and iOS apps

Shinobi Mobile Apps for both Android and iOS are available though [this](https://cdn.shinobi.video/installers/ShinobiMobile/) public test.

## Tips and tricks

### Delay between camera video and Shinobi

Some level of a lag or delay between the camera and the Shinobi dashboard is normal and dependent on stream type and video settings. See [upstream documentation](https://hub.shinobi.video/articles/view/Eug1dxIdhwY6zTw) for some tips on minimizing the delay.

### Motion/object detection natively in Shinobi

Shinobi can monitor a video feed and only record if motion is detected. Full frame or trigger areas are natively supported. See the [setting-up-motion-detection](https://shinobi.video/docs/configure#content-setting-up-motion-detection) article of upstream's documentation.

### Motion/object detection from within the camera

Some camera manufactures offer native motion/object detection within the firmware of the camera itself. Shinobi can accept external event to trigger a record when motion is detected by the camera and these events are communicated by either [SMTP](https://hub.shinobi.video/articles/view/Qdu39Dp8zDqWIA0) or [FTP](https://shinobi.video/articles/2019-02-23-how-to-use-ftpbased-event-triggering-in-shinobi).

> **Note:** Adjustment to a higher value to the **Segment length** variable might be needed if there is a lag between when the camera detects motion and when Shinobi triggers the start of video. To test this, simply watch the live stream while someone triggers motion. Observe the time from the camera's clock when the motion was triggered and compare that to the video. Set a higher value and test again.

Since our package is not running `node` as root, it cannot use the native ports for these services (25 for STMP and 21 for FTP).

It is recommended to simply select a port above 1,000 for these services on Shinobi and within the camera.

If using the native ports is a hard requirement, use a [drop-in snippet](Systemd.md#drop-in-files) for `shinobi-camera.service`:

```
[Service]
AmbientCapabilities=CAP_NET_BIND_SERVICE
```

## Resources

- [Shinobi docs](https://shinobi.video/docs/) - Official docs and guides.
- [iSpy camera database](https://www.ispyconnect.com/cameras) - Large database of URLs for various cameras.
- [Shinobi camera database](https://hub.shinobi.video/explore) - Searchable database of supported cameras including things such as protocols, URLs for streams, and other technical specs.
- [Home assistant camera database](https://community.home-assistant.io/t/stream-component-confirmed-cameras-and-configurations/106729) - Another resource for finding URLs for streams.

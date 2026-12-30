---
title: "Orthanc"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Orthanc"
license: "GFDL-1.3-or-later"
categories: ["Servers"]
revision: 828031
updated: "2025-03-01"
---

# Orthanc

[Orthanc](https://en.wikipedia.org/wiki/Orthanc_%28software%29) is a lightweight open-source standalone [DICOM](https://en.wikipedia.org/wiki/DICOM) server which can be extended via its [RESTful API](https://en.wikipedia.org/wiki/RESTful_API) and plugin mechanism allowing new modules to be developed. Orthanc is built on top of [dcmtk](https://archlinux.org/packages/?name=dcmtk). A Web viewer, a [PostgreSQL](PostgreSQL.md) database back-end, a [MySQL](MySQL.md) database back-end, and a reference implementation of [DICOMweb](https://en.wikipedia.org/wiki/DICOMweb) are currently freely available as plugins. [\[1\]](https://www.orthanc-server.com/static.php?page=about)

## Installation

[Install](Help/Reading.md#installation-of-packages) the [orthanc](https://aur.archlinux.org/packages/orthanc/) (AUR) package.

The latter will require [dcmtk](https://archlinux.org/packages/?name=dcmtk) which is a collection of libraries and applications implementing large parts the DICOM standard.

Each time the lib [icu](https://archlinux.org/packages/?name=icu) is updated, you will have to rebuild [dcmtk](https://archlinux.org/packages/?name=dcmtk), otherwise [orthanc](https://aur.archlinux.org/packages/orthanc/) (AUR) will complain.

To launch Orthanc, simply [start/enable](Help/Reading.md#control-of-systemd-units) `orthanc.service`.

- The DICOM files you upload to the Orthanc application are stored in `/var/lib/orthanc/`.
- The JSON server configuration file is stored as `/etc/webapps/orthanc/config.json`.

## Plugins

Orthanc is provided with a bunch of [plugins](https://book.orthanc-server.com/plugins.html), whose some of the official ones are packaged for Arch Linux as well.

### Web viewer

This official plugin extends Orthanc with a Web viewer of medical images.[\[2\]](https://book.orthanc-server.com/plugins/webviewer.html)

Install [orthanc-plugin-web-viewer](https://aur.archlinux.org/packages/orthanc-plugin-web-viewer/) (AUR)

Add the path to the lib in the `Plugins` node of the JSON server configuration

```
"Plugins" : [
  "/usr/share/orthanc/plugins/libOrthancWebViewer.so",
],
```

[Restart](Help/Reading.md#control-of-systemd-units) the `orthanc.service` for the changes to take effect.

### DICOMweb

This official plugin extends Orthanc with support of the DICOMweb protocols. More precisely, the plugin introduces a basic, reference implementation of WADO-URI, WADO-RS, QIDO-RS and STOW-RS, following DICOM PS3.18. The plugin simultaneously turns Orthanc into a DICOMweb server and into a DICOMweb client.[\[3\]](https://book.orthanc-server.com/plugins/dicomweb.html)

Install [orthanc-plugin-dicomweb](https://aur.archlinux.org/packages/orthanc-plugin-dicomweb/) (AUR)

Add the path to the lib in the `Plugins` node of the JSON server configuration

```
"Plugins" : [
  "/usr/share/orthanc/plugins/libOrthancDicomWeb.so",
],
```

[Restart](Help/Reading.md#control-of-systemd-units) the `orthanc.service` for the changes to take effect.

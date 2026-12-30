---
title: "MongoDB"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MongoDB"
license: "GFDL-1.3-or-later"
categories: ["Database management systems"]
revision: 877794
updated: "2026-06-04"
---

# MongoDB

MongoDB (from hu**mongo**us) is a source-available document-oriented database system developed and supported by [MongoDB Inc. (formerly 10gen)](https://www.mongodb.com/). It is part of the NoSQL family of database systems. Instead of storing data in tables as is done in a "classical" relational database, MongoDB stores structured data as JSON-like documents with dynamic schemas (MongoDB calls the format [BSON](https://bsonspec.org/)), making the integration of data in certain types of applications easier and faster.

## Installation

MongoDB has been removed from the [official repositories](https://wiki.archlinux.org/title/Official_repositories) due to its re-licensing issues [\[1\]](https://lists.archlinux.org/archives/list/arch-dev-public@lists.archlinux.org/thread/OY2DLNWTZOBPAHFE5FSV4Q6AIWGZO6KV/).

[Install](Help/Reading.md#installation-of-packages) one of the following for the latest version available:

- [mongodb](https://aur.archlinux.org/packages/mongodb/) (AUR) - builds from source.
- [mongodb-bin](https://aur.archlinux.org/packages/mongodb-bin/) (AUR) - prebuilt MongoDB binary extracted from [official MongoDB Ubuntu repository](https://repo.mongodb.org/apt/ubuntu/) packages. Compilation options used are unknown.

Alternatively, there are older versions of MongoDB available:

- [mongodb50](https://aur.archlinux.org/packages/mongodb50/) (AUR), [mongodb50-bin](https://aur.archlinux.org/packages/mongodb50-bin/) (AUR)
- [mongodb44](https://aur.archlinux.org/packages/mongodb44/) (AUR), [mongodb44-bin](https://aur.archlinux.org/packages/mongodb44-bin/) (AUR)
- [mongodb42-bin](https://aur.archlinux.org/packages/mongodb42-bin/) (AUR)
- [mongodb40-bin](https://aur.archlinux.org/packages/mongodb40-bin/) (AUR)
- [mongodb36-bin](https://aur.archlinux.org/packages/mongodb36-bin/) (AUR)
- [mongodb34-bin](https://aur.archlinux.org/packages/mongodb34-bin/) (AUR)
- [mongodb32-bin](https://aur.archlinux.org/packages/mongodb32-bin/) (AUR)

### Tools

Other MongoDB tools can be found packaged as well:

- **MongoDB Shell** — The new *mongosh* tool, which replaces the legacy *mongo* shell[\[2\]](https://www.mongodb.com/docs/v5.0/reference/program/mongo/). It's compatible with MongoDB 4.0 or newer.
  <https://www.mongodb.com/docs/mongodb-shell/> || [mongosh-bin](https://aur.archlinux.org/packages/mongosh-bin/) (AUR)

- **MongoDB Compass** — the GUI interactive tool for querying, optimizing, and analyzing MongoDB data. Based on the [Electron](Electron.md) platform.
  <https://www.mongodb.com/docs/compass/> || [mongodb-compass](https://aur.archlinux.org/packages/mongodb-compass/) (AUR), [mongodb-compass-readonly](https://aur.archlinux.org/packages/mongodb-compass-readonly/) (AUR), [mongodb-compass-isolated](https://aur.archlinux.org/packages/mongodb-compass-isolated/) (AUR)

- **MongoDB Database Tools** — Provides import, export, and diagnostic capabilities
  <https://www.mongodb.com/docs/database-tools/> || [mongodb-tools](https://aur.archlinux.org/packages/mongodb-tools/) (AUR)

- **Mingo** — A proprietary, EULA licensed, MongoDB GUI built on [Electron](Electron.md), designed to aid MongoDB developers with managing their databases.
  <https://mingo.io/> || [mingo](https://aur.archlinux.org/packages/mingo/) (AUR)

## Usage

[Start](Help/Reading.md#control-of-systemd-units)/[Enable](Help/Reading.md#control-of-systemd-units) the `mongodb.service` daemon.

> **Note:** During the first startup of the mongodb service, it will [pre-allocate space](https://docs.mongodb.com/manual/faq/storage/#preallocated-data-files), by creating large files (for its journal and other data). This step may take a while, during which the MongoDB shell is unavailable.

To access the MongoDB shell [\[3\]](https://docs.mongodb.com/mongodb-shell/):

```
$ mongosh
```

Or, if authentication is configured:

```
$ mongosh -u userName
```

> **Warning:** The legacy *mongo* shell has been deprecated in MongoDB v5.0 and replaced with *mongosh*[\[4\]](https://www.mongodb.com/docs/v5.0/reference/program/mongo/#mongodb-binary-bin.mongo). Although it is available in some MongoDB packages, it is highly recommended that you switch it starting in version 5.0.

## Configuration

### File Format

MongoDB uses a YAML-based configuration file format. See <https://docs.mongodb.com/manual/reference/configuration-options/> for available configuration options.

`/etc/mongodb.conf`
```
systemLog:
   destination: file
   path: "/var/log/mongodb/mongod.log"
   logAppend: true
storage:
   journal:
      enabled: true
processManagement:
   fork: true
net:
   bindIp: 127.0.0.1
   port: 27017
setParameter:
   enableLocalhostAuthBypass: false
..
```

### Requiring Authentication

> **Warning:** By default, MongoDB does not require any authentication! Although, MongoDB only listens on the `localhost` interface by default to prevent outside access. This will still allow any local user to connect without authenticating and may exposes the database(s). It is recommended to enable access control to prevent any unwanted access. If you set MongoDB to listen on `0.0.0.0` you MUST enable access control or your data will be stolen and held ransom.

To create a MongoDB user account with administrator access [\[5\]](https://docs.mongodb.com/manual/tutorial/enable-authentication/):

`$ mongosh`
```
use admin
db.createUser(
  {
    user: "myUserAdmin",
    pwd: "abc123",
    roles: [ { role: "userAdminAnyDatabase", db: "admin" }, "readWriteAnyDatabase" ]
  }
)
```

[Append](Help/Reading.md#append-add-create-edit) the following to your `/etc/mongodb.conf`.

`/etc/mongodb.conf`
```
security:
  authorization: "enabled"
```

[Restart](Help/Reading.md#control-of-systemd-units) `mongodb.service`.

### NUMA

Running MongoDB with Non-Uniform Memory Access (NUMA) can significantly impact performance. [\[6\]](https://docs.mongodb.com/manual/administration/production-notes/#mongodb-and-numa-hardware)

To see if your system uses NUMA:

```
# dmesg | grep -i numa
```

Also, `/var/log/mongodb/mongod.log` will show warnings if NUMA is in use and MongoDB is not started through `numactl`. (The `mongo` shell will also show this, but only if you do not have authentication enabled.)

If your system uses NUMA, to improve performance, you should make MongoDB start through `numactl`.

[Edit](Systemd.md#editing-provided-units) `mongodb.service` according to the package you installed.

If using [mongodb](https://aur.archlinux.org/packages/mongodb/) (AUR), change it from:

```
ExecStart=/usr/bin/mongod $OPTIONS
```

To:

```
ExecStart=/usr/bin/numactl --interleave=all /usr/bin/mongod $OPTIONS
```

If using [mongodb-bin](https://aur.archlinux.org/packages/mongodb-bin/) (AUR), change it from:

```
ExecStart=/usr/bin/mongod --quiet --config /etc/mongodb.conf
```

To:

```
ExecStart=/usr/bin/numactl --interleave=all /usr/bin/mongod --quiet --config /etc/mongodb.conf
```

Zone claim also needs to be disabled, but on arch, `/proc/sys/vm/zone_reclaim_mode` defaults to `0`.

[Reenable](Help/Reading.md#control-of-systemd-units) and [Restart](Help/Reading.md#control-of-systemd-units) `mongodb.service` as needed.

### Clean Start and Stop

By default, [systemd](Systemd.md) immediately kills anything after asking it to start or stop, if it has not finished doing so within 90 seconds.

[mongodb](https://aur.archlinux.org/packages/mongodb/) (AUR) makes [systemd](Systemd.md) wait as long as it takes for MongoDB to start, but [mongodb-bin](https://aur.archlinux.org/packages/mongodb-bin/) (AUR) does not. Both packages allow [systemd](Systemd.md) to kill MongoDB after it is asked to stop, if it has not finished within 90 seconds.

Large MongoDB databases can take a considerable amount of time to cleanly shut down, especially if swap is being used. (An active 450GB database on a top of the line NVMe with 64GB RAM and 16GB swap can take an hour to shut down.)

By default, MongoDB uses journaling. [\[7\]](https://docs.mongodb.com/manual/reference/configuration-options/#storage-options) With journaling, an unclean shutdown should not pose a risk of data loss. But, if not shutdown cleanly, large MongoDB databases can take a considerable amount of time to start back up. In this case, choosing whether to require a clean shutdown is a choice of a slower shutdown versus a slower startup. [\[8\]](https://groups.google.com/forum/?utm_medium=email&utm_source=footer#!msg/mongodb-user/KjBU_GcNcmw/gR2UxRIFAgAJ)

> **Warning:** If you disable journaling, failing to require a clean shutdown severely risks data loss, so you really need to require a clean shutdown. [\[9\]](https://docs.mongodb.com/manual/tutorial/recover-data-following-unexpected-shutdown/)

To prevent [systemd](Systemd.md) from killing MongoDB after 90 seconds, [edit](Systemd.md#editing-provided-units) `mongodb.service`.

To allow MongoDB to cleanly shutdown, [append](Help/Reading.md#append-add-create-edit) to the `[Service]` section: (On large databases, this may substantially slow down your system shutdown time, but speeds up your next MongoDB start time)

```
TimeoutStopSec=infinity
```

If MongoDB needs a long time to start back up, it can be very problematic for [systemd](Systemd.md) to keep killing and restarting it every 90 seconds [\[10\]](https://jira.mongodb.org/browse/SERVER-38086), so [mongodb](https://aur.archlinux.org/packages/mongodb/) (AUR) prevents this. If using [mongodb-bin](https://aur.archlinux.org/packages/mongodb-bin/) (AUR), to make [systemd](Systemd.md) wait as long as it takes for MongoDB to start, [append](Help/Reading.md#append-add-create-edit) to the `[Service]` section:

```
TimeoutStartSec=infinity
```

## Troubleshooting

### MongoDB will not start

If MongoDB will not start, and you just upgraded to [mongodb](https://aur.archlinux.org/packages/mongodb/) (AUR) 4.0.6-2+, you probably have a custom `/etc/mongodb.conf`. When MongoDB was in the [Official repositories](https://wiki.archlinux.org/title/Official_repositories), it used an Arch-specific configuration file that used the systemd service type of simple. It now supplies upstream's systemd service and configuration files, which instead use a systemd service type of forking. Pacman will automatically upgrade your systemd service file, but will only automatically upgrade your `/etc/mongodb.conf` [if you never modified it](https://wiki.archlinux.org/title/Pacman/Pacnew_and_Pacsave). In that case, systemd will be expecting `mongod` to fork, but its configuration file will tell it not to. You need to: switch to the new configuration file installed at `/etc/mongodb.conf.pacnew`, and duplicate changes you made to the old one that you still need, considering the new one is now in the YAML format, and the old one is probably in the MongoDB 2.4 format; or modify your existing one to enable forking. (To continue using the old 2.4 file format instead of YAML, adding `fork: true` should be what is needed.)

Check that `mongodb.service` is configured to use the correct database location.

Add `--dbpath /var/lib/mongodb` to the `ExecStart` line:

```
ExecStart=/usr/bin/numactl --interleave=all mongod --quiet --config /etc/mongodb.conf --dbpath /var/lib/mongodb
```

Check that there is at least 3GB space available for its journal files, otherwise mongodb can fail to start (without issuing a message to the user):

```
$ df -h /var/lib/mongodb/
```

Check if the `mongod.lock` lock file is empty or not:

```
# ls  -lisa /var/lib/mongodb
```

If it is, [stop](Help/Reading.md#control-of-systemd-units) `mongodb.service`. Run a repair on the database, specifying the dbpath (`/var/lib/mongodb/` is the default `--dbpath` in Arch Linux):

```
# mongod --dbpath /var/lib/mongodb/ --repair
```

Upon completion, the dbpath should contain the repaired data files and an empty `mongod.lock` file.

> **Warning:** In dire situations, you can remove the file, start the database using the possibly corrupt files, and attempt to recover data from the database. However, it is impossible to predict the state of the database in these situations. See [upstream document for detail](https://docs.mongodb.com/manual/tutorial/recover-data-following-unexpected-shutdown/).

After running the repair as root, the files will be owned by the root user, whilst Arch Linux runs it under a different user. You will need to use chown to change the ownership of the files back to the correct user. See following link for further details: [Further reference](http://earlz.net/view/2011/03/11/0015/mongodb-and-arch-linux)

```
# chown -R mongodb: /var/{log,lib}/mongodb/
```

#### Switching to a different version / Clean install

After removing a version of MongoDB and installing a different version, MongoDB might not start. In that case, try removing and recreating these folders (note that these will delete your database):

```
$ rm -r /var/{lib,log}/mongodb
$ mkdir /var/{lib,log}/mongodb
$ chown -R mongodb:mongodb /var/{log,lib}/mongodb/
```

#### Some computer just cannot run MongoDB

Some computers simply will not run MongoDB because their CPU architecture does not have the instruction set needed to run it. For instance, MongoDB was able to be installed on a [GPD MicroPC](GPD_MicroPC.md) which has an Intel "Gemini Lake Refresh"/[Goldmount Plus](https://en.wikipedia.org/wiki/Goldmont_Plus) microarchitecture, but running the MongoDB Shell returned the following:

`$ mongosh 'mongodb://localhost:27017'`
```
Current Mongosh Log ID: 642b48661e2fc4dd5bda05d0
Connecting to:          mongodb://localhost:27017/?directConnection=true&serverSelectionTimeoutMS=2000&appName=mongosh+1.8.0
MongoNetworkError: connect ECONNREFUSED 127.0.0.1:27017
```

Furthermore, `coredumpctl info` reported a signal `4 (ILL)` meaning that an illegal instruction execution was attempted. In other words, the computer did not have the instruction set to run this program, at least not locally.

It was able to connect to MongoDB Atlas where the server is hosted remotely on a machine that can run MongoDB, no `mongodb.service` required.

### Warning about Transparent Huge Pages (THP)

One may want to permanently disable this feature by using a [tmpfile](Systemd.md#systemd-tmpfiles---temporary-files):

`/etc/tmpfiles.d/mongodb.conf`
```
w /sys/kernel/mm/transparent_hugepage/enabled - - - - never
w /sys/kernel/mm/transparent_hugepage/defrag - - - - never
```

Use [sysctl](Sysctl.md) to disable THP at runtime:

```
# echo never > /sys/kernel/mm/transparent_hugepage/enabled
# echo never > /sys/kernel/mm/transparent_hugepage/defrag
```

### Warning about Soft rlimits too low

If you are using systemd service, then [edit](Systemd.md#editing-provided-units) the unit file:

```
[Service]
# Other directives omitted
# (file size)
LimitFSIZE=infinity
# (cpu time)
LimitCPU=infinity
# (virtual memory size)
LimitAS=infinity
# (locked-in-memory size)
LimitMEMLOCK=infinity
# (open files)
LimitNOFILE=64000
# (processes/threads)
LimitNPROC=64000
```

See following link for further details: [Further reference](https://docs.mongodb.com/manual/reference/ulimit/#review-and-set-resource-limits)

---
title: "Apache Spark"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Apache_Spark"
license: "GFDL-1.3-or-later"
categories: ["Distributed computing"]
revision: 867899
updated: "2026-03-01"
---

# Apache Spark

**Related articles**

- [Hadoop](Hadoop.md)

[Apache Spark](https://spark.apache.org) is an open-source cluster computing framework originally developed in the AMPLab at UC Berkeley. In contrast to [Hadoop](Hadoop.md)'s two-stage disk-based MapReduce paradigm, Spark's in-memory primitives provide performance up to 100 times faster for certain applications. By allowing user programs to load data into a cluster's memory and query it repeatedly, Spark is well-suited to machine learning algorithms.

## Installation

Install the [apache-spark](https://aur.archlinux.org/packages/apache-spark/) (AUR) package.

## Configuration

Some environment variables are set in `/etc/profile.d/apache-spark.sh`.

| ENV | Value | Description |
|---|---|---|
| PATH | `$PATH:/opt/apache-spark/bin` | Spark binaries |

You may need to adjust your `PATH` [environment variable](Environment_variables.md) if your shell inhibits `/etc/profile.d`:

```
export PATH=$PATH:/opt/apache-spark/bin
```

## Enable R support

The [R](R.md) package [sparkR](https://spark.apache.org/docs/latest/sparkr.html) is distributed with the package but not built during installation. To connect to Spark from R you must first build the package by running

```
# $SPARK_HOME/R/install-dev.sh
```

as described in `$SPARK_HOME/R/README.md`. You may also wish to build the package documentation following the instructions in `$SPARK_HOME/R/DOCUMENTATION.md`.

Once the sparkR R package has been built you can connect using `/usr/bin/sparkR`.

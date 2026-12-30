---
title: "Elasticsearch"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Elasticsearch"
license: "GFDL-1.3-or-later"
categories: ["Database management systems"]
revision: 857967
updated: "2025-12-20"
---

# Elasticsearch

From [Wikipedia:Elasticsearch](https://en.wikipedia.org/wiki/Elasticsearch):

[Elasticsearch](https://www.elastic.co/products/elasticsearch) is a search engine based on [Lucene](https://lucene.apache.org/). It provides a distributed, multitenant-capable full-text search engine with an HTTP web interface and schema-free JSON documents. Elasticsearch is developed in Java and is released as open source under the terms of the Apache License.

## Installation

Elasticsearch now requires [jre-openjdk-headless](https://archlinux.org/packages/?name=jre-openjdk-headless), see [Java](Java.md).

[Install](Help/Reading.md#installation-of-packages) the [elasticsearch](https://aur.archlinux.org/packages/elasticsearch/) (AUR) package.

## Running

If you do not have a keystore at `/usr/share/elasticsearch/config/elasticsearch.keystore`, you need to create one before starting Elasticsearch:

```
# elasticsearch-keystore create
```

Afterwards, you can [start/enable](Help/Reading.md#control-of-systemd-units) `elasticsearch.service`.

Ensure Elasticsearch is running and accessible by using [curl](https://archlinux.org/packages/?name=curl), `curl '<protocol>://<host>:<port>'`:

`curl http://127.0.0.1:9200`
```
{
  "name" : "Sunder",
  "cluster_name" : "elasticsearch",
  "cluster_uuid" : "*cluster-uuid*",
  "version" : {
    "number" : "2.4.1",
    "build_hash" : "c67dc32e24162035d18d6fe1e952c4cbcbe79d16",
    "build_timestamp" : "2016-09-27T18:57:55Z",
    "build_snapshot" : false,
    "lucene_version" : "5.5.2"
  },
  "tagline" : "You Know, for Search"
}
```

## Configuration

The main Elasticsearch configuration file is well-documented and located at `/etc/elasticsearch/elasticsearch.yml`.

- By default Elasticsearch is public accessible, it may be preferred to allow only access on the host instead:

```
network.host: 127.0.0.1
```

- It is possible to use a custom port instead of the default `9200`:

```
http.port: 9200
```

> **Warning:** elasticsearch.service can be terminated because of memory overuse: "A process of this unit has been killed by the OOM killer."

You may want to change the default initial and maximum allowed memory usage [\[1\]](https://www.elastic.co/guide/en/elasticsearch/reference/current/heap-size.html):

`/etc/elasticsearch/jvm.options.d/.options`
```
# Xms represents the initial size of total heap space
# Xmx represents the maximum size of total heap space

-Xms2g # e.g. 256m, 512m, 1g, 2g, ..
-Xmx2g # e.g. 256m, 512m, 1g, 2g, ..
```

Reduce from 4g to 2g if you get the Linux Out-Of-Memory error.

You might need to update the [vm.max_map_count](https://www.elastic.co/guide/en/elasticsearch/reference/5.2/vm-max-map-count.html) system limit:

```
# sysctl -w vm.max_map_count=262144
```

> **Note:** Installing [elasticsearch](https://aur.archlinux.org/packages/elasticsearch/) (AUR) provides already an increased `vm.max_map_count` as in `/usr/lib/sysctl.d/elasticsearch.conf`.

## Usage

Elasticsearch uses a REST API, see [Wikipedia:RESTful API](https://en.wikipedia.org/wiki/RESTful_API) for more information.

The [quick start](https://www.elastic.co/guide/en/elasticsearch/reference/current/getting-started.html) section of the [Elasticsearch guide](https://www.elastic.co/guide/en/elasticsearch/reference/current/index.html) should provide you with basic and detailed usage information.

The Elasticsearch server management (document maintenance, performing search, etc.) is usually done by [clients](https://www.elastic.co/guide/en/elasticsearch/client/index.html), that should provide a seamless integration with the preferred programming language.

Useful tools to manage ElasticSearch instances and clusters like [ElasticHQ](http://www.elastichq.org), [Elasticsearch GUI](https://github.com/jettro/elasticsearch-gui), [Kibana](https://www.elastic.co/products/kibana) and [Adminer](Adminer.md) are also available to simplify management.

## Basic Security

Security is enabled and configured by default in Elasticsearch 8.0 and later. Elasticsearch provides [documentation](https://www.elastic.co/guide/en/elasticsearch/reference/8.1/security-basic-setup.html) to set up the mandatory basic security feature.

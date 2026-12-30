---
title: "Apache Kafka"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Apache_Kafka"
license: "GFDL-1.3-or-later"
categories: ["Development", "Apache"]
revision: 857506
updated: "2025-12-20"
---

# Apache Kafka

[Apache Kafka](https://kafka.apache.org) is a distributed streaming platform that:

1. Lets you publish and subscribe to streams of records. In this respect it is similar to a message queue or enterprise messaging system.
2. Lets you store streams of records in a fault-tolerant way.
3. Lets you process streams of records as they occur.

## Installation

Install the [kafka](https://archlinux.org/packages/?name=kafka) package.

[Start](Help/Reading.md#control-of-systemd-units) `kafka.service`, which should also automatically [start/enable](Help/Reading.md#control-of-systemd-units) `zookeeper@kafka.service` as well.

## Confluent Platform

To use the Confluent Platform or Confluent Server, install the [confluent-platform](https://aur.archlinux.org/packages/confluent-platform/) (AUR) package. [confluent-platform](https://aur.archlinux.org/packages/confluent-platform/) (AUR) install the following services:

- ksqlDB - `confluent-ksqldb.service`
- Schema Registry - `confluent-schema-registry.service`
- REST Proxy - `confluent-kafka-rest.service`
- Confluent Control Center - `confluent-control-center.service`
- Confluent Server - `confluent-server.service`

## Usage

For usage see [official documentation](https://kafka.apache.org/quickstart#quickstart_createtopic)

## Clients

- C - [librdkafka-git](https://aur.archlinux.org/packages/librdkafka-git/) (AUR)
- PHP - [php-rdkafka](https://aur.archlinux.org/packages/php-rdkafka/) (AUR)
- Python - <https://github.com/dpkp/kafka-python>
- .Net - <https://github.com/confluentinc/confluent-kafka-dotnet>
- Go - <https://github.com/confluentinc/confluent-kafka-go>

For additional clients, see the [official client list](https://cwiki.apache.org/confluence/display/KAFKA/Clients).

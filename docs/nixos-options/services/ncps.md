---
title: "services.ncps"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ncps"
license: "MIT"
options: 70
---

# services.ncps

## `services.ncps.enable`

Whether to enable ncps: Nix binary cache proxy service implemented in Go.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.package`

The ncps package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ncps
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.analytics.reporting.enable`

Enable reporting anonymous usage statistics (DB type, Lock type, Total Size) to the project maintainers.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.analytics.reporting.samples`

Whether to enable Enable printing the analytics samples to stdout. This is useful for debugging and verification purposes only..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.allowDeleteVerb`

Whether to enable Whether to allow the DELETE verb to delete narinfo and nar files from the cache. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.allowPutVerb`

Whether to enable Whether to allow the PUT verb to push narinfo and nar files directly to the cache. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.enabled`

Whether to enable Whether to enable Content-Defined Chunking (CDC) for deduplication (experimental). .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.avg`

The average chunk size for CDC in bytes.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
65536
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.backgroundWorkers`

Number of background workers for lazy chunking. When null, ncps defaults to the number of CPUs.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.chunkWaitTimeout`

Maximum time progressive CDC streaming waits for the next chunk to be produced/become readable before failing the transfer. Keep it below your reverse-proxy gateway timeout so a stalled chunk on high-latency storage surfaces as a retryable error to the client rather than a gateway 504.

**Type:** `string`

**Default:**

```nix
"30s"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.deleteDelay`

Delay before deleting the compressed NAR files after chunking completes. When null, ncps uses its default (24h).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"24h"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.lazyChunking`

Whether to enable lazy chunking: store the compressed NAR first and chunk it in the background instead of synchronously on upload .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.lazyCleanupSchedule`

Cron schedule for cleaning up deleted NAR files after lazy chunking. When null, ncps uses its default (@every 1h).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"@every 1h"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.lazyRecoveryBatchSize`

Maximum number of stuck NARs to process per recovery cron run. When null, ncps uses its default (100).

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.lazyRecoverySchedule`

Cron schedule for recovering stuck CDC NARs. When null, ncps uses its default (@every 5m).

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"@every 5m"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.max`

The maximum chunk size for CDC in bytes.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
262144
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.cdc.min`

The minimum chunk size for CDC in bytes.

**Type:** `32 bit unsigned integer; between 0 and 4294967295 (both inclusive)`

**Default:**

```nix
16384
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.database.pool.maxIdleConns`

Maximum number of idle connections in the pool (0 = use database-specific defaults).

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.database.pool.maxOpenConns`

Maximum number of open connections to the database (0 = use database-specific defaults).

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.databaseURL`

The URL of the database (currently only SQLite is supported)

**Type:** `null or string`

**Default:**

```nix
"sqlite:/var/lib/ncps/db/db.sqlite"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.databaseURLFile`

File containing the URL of the database.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.getTokenFile`

File containing a bearer token required to access the GET and HEAD routes. When set, requests without a matching `Authorization: Bearer <token>` header are rejected with 401 Unauthorized. The /healthz and /metrics routes are always exempt.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.hostName`

The hostname of the cache server. **This is used to generate the private key used for signing store paths (.narinfo)**

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.inflightStaging.enable`

Whether to enable in-flight NAR staging: serve a NAR cross-instance while it is still downloading by staging it to shared storage as part-objects once another replica waits for it. An HA-safe alternative to CDC; only active with a distributed (Redis) lock backend .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.inflightStaging.partSize`

Size in bytes of each in-flight staging part-object (a transport unit, distinct from CDC chunk sizes). Defaults to 8 MiB.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
8388608
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.inflightStaging.retention`

Grace period to retain in-flight staging part-objects after the NAR's final representation is committed, so in-flight readers drain before reclamation.

**Type:** `string`

**Default:**

```nix
"5m"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.allowDegradedMode`

Allow falling back to local locks if Redis is unavailable (WARNING: breaks HA guarantees).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.backend`

Lock backend to use: 'local' (single instance), 'redis' (distributed).

**Type:** `one of "local", "redis"`

**Default:**

```nix
"local"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.downloadTTL`

TTL for download locks (per-hash locks).

**Type:** `string`

**Default:**

```nix
"5m0s"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.lruTTL`

TTL for LRU lock (global exclusive lock).

**Type:** `string`

**Default:**

```nix
"30m0s"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.redisKeyPrefix`

Prefix for all Redis lock keys (only used when Redis is configured).

**Type:** `string`

**Default:**

```nix
"ncps:lock:"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.retry.initialDelay`

Initial retry delay for distributed locks.

**Type:** `string`

**Default:**

```nix
"100ms"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.retry.jitter`

Enable jitter in retry delays to prevent thundering herd.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.retry.maxAttempts`

Maximum number of retry attempts for distributed locks.

**Type:** `signed integer`

**Default:**

```nix
3
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lock.retry.maxDelay`

Maximum retry delay for distributed locks (exponential backoff caps at this).

**Type:** `string`

**Default:**

```nix
"2s"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lru.schedule`

The cron spec for cleaning the store to keep it under config.ncps.cache.maxSize. Refer to https://pkg.go.dev/github.com/robfig/cron/v3#hdr-Usage for documentation.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"0 2 * * *"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.lru.scheduleTimeZone`

The name of the timezone to use for the cron schedule. See <https://en.wikipedia.org/wiki/List_of_tz_database_time_zones> for a comprehensive list of possible values for this setting.

**Type:** `string`

**Default:**

```nix
"Local"
```

**Example:**

```nix
"America/Los_Angeles"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.maxSize`

The maximum size of the store. It can be given with units such as 5K, 10G etc. Supported units: B, K, M, G, T.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"100G"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis`

Configure Redis.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis.addresses`

A list of host:port for the Redis servers that are part of a cluster. To use a single Redis instance, just set this to its single address.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
''
  ["redis0:6379" "redis1:6379"]
''
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis.database`

Redis database number (0-15)

**Type:** `signed integer`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis.password`

Redis password for authentication (for Redis ACL).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis.passwordFile`

File containing the redis password for authentication (for Redis ACL).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis.poolSize`

Redis connection pool size.

**Type:** `signed integer`

**Default:**

```nix
10
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis.useTLS`

Use TLS for Redis connection.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.redis.username`

Redis username for authentication (for Redis ACL).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.requireTrustedSignature`

Whether to enable rejecting narinfos uploaded via PUT that do not carry a signature trusted by config.ncps.cache.trustedUploadKeys (fail-closed). Only relevant when config.ncps.cache.allowPutVerb is enabled .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.secretKeyPath`

The path to load the secretKey for signing narinfos. Leave this empty to automatically generate a private/public key.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.signNarinfo`

Whether to sign narInfo files or passthru as-is from upstream

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.local`

The local directory for storing configuration and cached store paths. This is ignored if services.ncps.cache.storage.s3 is not null.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/ncps"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.s3`

Use S3 for storage instead of local storage.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.s3.accessKeyIdPath`

The path to a file containing only the access-key-id.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.s3.bucket`

The name of the S3 bucket.

**Type:** `string`

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.s3.endpoint`

S3-compatible endpoint URL with scheme.

**Type:** `string`

**Example:**

```nix
"https://s3.amazonaws.com"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.s3.forcePathStyle`

Force path-style S3 addressing (bucket/key vs key.bucket).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.s3.region`

The S3 region.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.s3.secretAccessKeyPath`

The path to a file containing only the secret-access-key.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.storage.statTimeout`

Maximum time the NAR read path waits on a storage presence probe before treating presence as undetermined. Keep it below your reverse-proxy read timeout so a stat blocked on slow storage (e.g. a hard NFS mount) does not let the proxy abort the response mid-body. Set to `0` to disable the bound.

**Type:** `string`

**Default:**

```nix
"5s"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.tempPath`

The path to the temporary directory that is used by the cache to download NAR files

**Type:** `absolute path`

**Default:**

```nix
"/tmp"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.trustedUploadKeys`

A list of `name:base64` public keys, in nix format, authorizing PUT uploads when config.ncps.cache.requireTrustedSignature is enabled. This is independent of config.ncps.cache.upstream.publicKeys.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "cache.example.com-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="
]
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.upstream.dialerTimeout`

Timeout for establishing TCP connections to upstream caches (e.g., 3s, 5s, 10s).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.upstream.publicKeys`

A list of public keys of upstream caches in the format `host[-[0-9]*]:public-key`. This flag is used to verify the signatures of store paths downloaded from upstream caches.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY="
]
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.upstream.responseHeaderTimeout`

Timeout for waiting for upstream server's response headers.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"5s"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.cache.upstream.urls`

A list of URLs of upstream binary caches.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "https://cache.nixos.org"
]
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.logLevel`

Set the level for logging. Refer to <https://pkg.go.dev/github.com/rs/zerolog#readme-leveled-logging> for more information.

**Type:** `one of "trace", "debug", "info", "warn", "error", "fatal", "panic"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.netrcFile`

The path to netrc file for upstream authentication. When unspecified ncps will look for \`\`\$HOME/.netrc\`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/nix/netrc"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.openTelemetry.enable`

Whether to enable Enable OpenTelemetry logs, metrics, and tracing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.openTelemetry.grpcURL`

Configure OpenTelemetry gRPC URL. Missing or "https" scheme enables secure gRPC, "insecure" otherwise. Omit to emit telemetry to stdout.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.prometheus.enable`

Whether to enable Enable Prometheus metrics endpoint at /metrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## `services.ncps.server.addr`

The address and port the server listens on.

**Type:** `string`

**Default:**

```nix
":8501"
```

**Declared in:** [nixos/modules/services/networking/ncps.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ncps.nix)

## Configuring the exporter

To configure the exporter, set batch_size, which defaults to 500 and should not exceed 2,000, and flush_interval, which defaults to 10 seconds, and retry_limit, which defaults to 3 but is ignored when dry_run is true, and dry_run itself, which defaults to false, as well as endpoint, which has no default and is required, and timeout, which defaults to 30 seconds and applies per request rather than per batch, and finally compression, which defaults to gzip and also accepts zstd or none.

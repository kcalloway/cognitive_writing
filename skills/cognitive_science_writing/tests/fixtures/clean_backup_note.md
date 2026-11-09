Our nightly backup job failed three times last week. Each failure happened during the 02:00 compaction window, when the database holds a lock on the largest tables. The backup tool waits 30 seconds for that lock and then gives up, so on nights when compaction runs long, the backup never starts.

We can fix this in two ways:

- Move the backup to 04:00, after compaction normally finishes.
- Raise the lock timeout to 10 minutes, so the backup waits for compaction instead of failing.

Moving the job is simpler, but compaction has run past 04:00 twice this quarter. Raising the timeout handles those nights too, so we recommend it.

Migration notes, week 2

We only migrate tenants with fewer than 50 users on weekends. Small tenants can be migrated on any day; on weekends, when support coverage is thin, we migrate nothing else.

Dana started the backfill for the large tenants at 22:00 on Wednesday. Running the backfill overnight, the replica fell behind by 40 minutes.

All of the alerts did not fire. Three of the five alerts fired; the disk alert and the replication-lag alert did not.

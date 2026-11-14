It is important to note that, following the implementation of the 3.2 release, there has been a significant increase in p99 latency for the checkout API, which rose from 180ms to 420ms. The investigation that was conducted by the platform team may potentially suggest that the cause could be related to the cache.

**Key Findings:**
- **Cache Hit Rate:** The hit rate experienced a reduction from 92% to 61%.
- **Root Cause:** The 3.2 release changed the cache key format to include the user's locale.
- **Impact:** Because of this, there are more distinct keys.
- **Result:** More requests miss the cache and go to the database.
- **Database Load:** This results in the database experiencing higher load, which leads to the realization of higher latency.

It should be noted that the team has not yet been able to achieve a confirmation of whether the new JSON serializer, which was also introduced in 3.2, is making a contribution to the latency increase as well.

**Recommendations:**
- **Revert:** Revert the cache key change.
- **Measure:** Perform a measurement of serializer cost in staging.

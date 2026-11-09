After the retry interval changed from 5 seconds to 1 second, the following effects occurred.

**Retries:** Requests were retried more often.
**Traffic:** This increased traffic to the service.
**Queue:** The extra traffic increased the queue length.
**Delay:** The longer queue increased response times.

It is important to note that the connection pool may potentially contribute to delays too, but its contribution has not been measured. Our recommendation is to perform a restoration of the 5-second retry interval.

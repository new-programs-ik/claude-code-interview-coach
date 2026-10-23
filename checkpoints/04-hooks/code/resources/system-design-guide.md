# System Design - interview guide

A repeatable 6-step flow so you never freeze on an open-ended prompt.

1. **Requirements** - clarify functional (what it does) and non-functional
   (scale, latency, availability, consistency). Ask before you design.
2. **Estimation** - back-of-envelope QPS, storage, and bandwidth. Rough is fine.
3. **API + data model** - the handful of endpoints and the core tables/records.
4. **High-level design** - draw the boxes: clients -> load balancer -> services
   -> datastore/cache -> queue. Explain each choice.
5. **Deep dive** - go deep on 1-2 components (e.g. the cache, the ID generation,
   the hot-partition problem).
6. **Scale & trade-offs** - "what breaks at 100x?" Talk replication, sharding,
   caching, and the trade-offs you're accepting.

**Remember:** interviewers score how you *reason about trade-offs*, not whether
you recall one "correct" architecture.

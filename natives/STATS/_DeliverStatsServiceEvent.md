---
ns: STATS
aliases: ["_DESTROY_ALL_QUEUED_ITEMS"]
confidence: rage.tools estimate low
---
## _DELIVER_STATS_SERVICE_EVENT

```c
// 0xF59D5BEF7D6BF7CB
void _DELIVER_STATS_SERVICE_EVENT();
```

## Research
```json
{
 "rva": "0x0445D280",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_DELIVER_STATS_SERVICE_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "1444872b0 pops one entry from the lock-free list 148568a78 and, if valid, hands it to manager 14a922f98 (+0x1400 queue, count +0x2008 < 0x100) or destroys it; one story000 call"
}
```

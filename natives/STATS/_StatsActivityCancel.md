---
ns: STATS
aliases: ["_STATS_TRACKING_CANCEL"]
confidence: rage.tools estimate low
---
## _STATS_ACTIVITY_CANCEL

```c
// 0x7EE09EF84C7AF587
void _STATS_ACTIVITY_CANCEL();
```

## Research
```json
{
 "rva": "0x044649C0",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STATS_ACTIVITY_CANCEL",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 143334a60 posts an empty message to the stats service; 0x9EDAAB12 calls it when flag 4 of f_348 / 32 of f_10 (set right after 0x98D4 start) is still set, then clears the flag"
}
```

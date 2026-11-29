---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_TRACKING_CANCEL

```c
// 0x7EE09EF84C7AF587
void _STATS_TRACKING_CANCEL();
```

## Research
```json
{
 "rva": "0x044649C0",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STATS_TRACKING_CANCEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 143334a60 posts empty message 0xc1; 0x7CCF4161 calls it when flag 4 of f_348 (set after 0x98D4E858) is still set, then clears the flag"
}
```

---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_LOG_EVENT_INT64

```c
// 0x591D551A3AEFC4CC
void _STAT_LOG_EVENT_INT64(unsigned int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044641C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_LOG_EVENT_INT64",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int64) -> 1433283e0 posts message 0xe3 (ctor 1433284b0); listener 143317350 sets stat 0x46A44D9D[key]=1 and writes the value to stat 0x055577D5[key]; scripts (0x9858A1A4, 2000) and (0x9858A1A4, sell_shop_default price)"
}
```

---
ns: STATS
aliases: ["_STAT_PURCHASE_ITEM"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_PURCHASE_COST

```c
// 0xC9DF3FBD9F04C379
void _STAT_RECORD_PURCHASE_COST(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464420",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_PURCHASE_COST",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts stats event 0xd7 via 1433262f0, listener writes the value into a keyed stat; shared passes a switch-derived category hash, count*unit price as int64 and p0.f_C0."
}
```

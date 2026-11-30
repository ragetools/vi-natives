---
ns: STATS
aliases: ["_STAT_PURCHASE_VALUE"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_PURCHASE_TOTAL

```c
// 0x7DD4B79896E5E480
void _STAT_RECORD_PURCHASE_TOTAL(Hash p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04464470",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_PURCHASE_TOTAL",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts stats event 0x98 via 143332c40; shared passes 0xDC73FF17 or p0.f_18 with the negated sum of two price fields (money spent)."
}
```

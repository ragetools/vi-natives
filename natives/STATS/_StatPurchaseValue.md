---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_PURCHASE_VALUE

```c
// 0x7DD4B79896E5E480
void _STAT_PURCHASE_VALUE(unsigned int p0, Any p1);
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
 "estimate": "STATS::_STAT_PURCHASE_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int64) -> 143332c40 posts message 0x98 (listener 145902970); shared passes 0xDC73FF17 or p0->f_18 with the negated sum of two price fields"
}
```

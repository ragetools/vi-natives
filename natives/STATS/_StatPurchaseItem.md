---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_PURCHASE_ITEM

```c
// 0xC9DF3FBD9F04C379
void _STAT_PURCHASE_ITEM(int p0, Any p1, int p2);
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
 "estimate": "STATS::_STAT_PURCHASE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (category hash, int64, int) -> 1433262f0 posts message 0xd7; listener 1433171b0 writes the value into a keyed stat; shared passes a switch hash, count*unit price, p0->f_C0"
}
```

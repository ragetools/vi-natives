---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_VIEWED_SHOP_CATEGORY

```c
// 0x96EBBC979964A1E8
void _STAT_VIEWED_SHOP_CATEGORY(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044647A0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_VIEWED_SHOP_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 1433316c0 posts a one-int stats message; shared passes \"All\" 0x45835226, \"VEHICLE\", \"Clothing\" from a shop browser"
}
```

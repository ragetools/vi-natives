---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_LOG_EVENT_VALUE

```c
// 0x76964E85722C83E5
void _STAT_LOG_EVENT_VALUE(unsigned int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04464210",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_LOG_EVENT_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int64) -> 143332a60 posts message 0xe4; listener 1433173b0 sets stat 0xAD7C68E4[key]=1; script (0x9858A1A4, sell_shop_default price)"
}
```

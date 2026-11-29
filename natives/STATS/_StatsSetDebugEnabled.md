---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_SET_DEBUG_ENABLED

```c
// 0x22844F89B113115E
void _STATS_SET_DEBUG_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464980",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATS_SET_DEBUG_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> handler only takes and releases the script lock (empty in retail, likely a debug native); shared calls it with 1"
}
```

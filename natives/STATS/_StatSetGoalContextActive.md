---
ns: STATS
aliases: ["_STATS_SET_DEBUG_ENABLED"]
confidence: rage.tools estimate low
---
## _STAT_SET_GOAL_CONTEXT_ACTIVE

```c
// 0x22844F89B113115E
void _STAT_SET_GOAL_CONTEXT_ACTIVE(BOOL p0);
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
 "estimate": "STATS::_STAT_SET_GOAL_CONTEXT_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "stub: handler only takes and releases the script lock (body compiled out in retail, likely debug); shared.cs calls it with 1 and 0 around goal-context code; name is a placeholder"
}
```

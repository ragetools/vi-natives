---
ns: STATS
confidence: rage.tools estimate low
---
## _IS_STAT_TRACKING_ENABLED

```c
// 0x189AD3A2FDAB671C
BOOL _IS_STAT_TRACKING_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x04460350",
 "calls": 9,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STATS::_IS_STAT_TRACKING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool byte DAT_1485687c0, set by 14332a8b0 and read by the metrics queue dispatch 141158ae0 (144edd480); scripts gate _STAT_ID_INCREMENT_INT on it; word guessed"
}
```

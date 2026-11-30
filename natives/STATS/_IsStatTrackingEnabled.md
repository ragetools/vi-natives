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
 "estimate_evidence": "Returns byte 1485687c0, the same flag the metrics queue dispatch reads before sending a metric (see 0x76FB); scripts gate building metric payloads and _STATS_ACTIVATE_GAME_MODE on it"
}
```

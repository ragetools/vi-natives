---
ns: FIRE
confidence: rage.tools estimate low
---
## _IS_FIRE_SPREAD_ENABLED

```c
// 0x16EB5DC7B31C08F6
BOOL _IS_FIRE_SPREAD_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x03C0EB60",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "FIRE::_IS_FIRE_SPREAD_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> !DAT_1492c7428, set to 1 by 1429df490 (reached from 1458a04d0/1458a1490); the one caller reads a field when true; estimate kept, nothing confirms fire"
}
```

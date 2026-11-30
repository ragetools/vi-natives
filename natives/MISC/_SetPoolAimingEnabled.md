---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_POOL_AIMING_ENABLED

```c
// 0x29D7CBBB791D763F
void _SET_POOL_AIMING_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91070",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_POOL_AIMING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "143e95c40 finds the table in the pool-table manager 0x149dc5d20 (143909240, shared with _SET_POOL_BALL_POSITION) and stores the bool at +0xbd0dc; the pool script sets 1 when a turn starts and 0 after"
}
```

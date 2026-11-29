---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_RESPAWN_TIME_OF_COMPOUND

```c
// 0x83CD1CF74C1DBDBA
void _SET_RESPAWN_TIME_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15D30",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_RESPAWN_TIME_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, int): thunk_FUN_142afb5b0 -> compound record FUN_142afa5f0 int +0x18; shared passes a date built by 0x78887E27 and the same value to BA22 right after, then reads _GET_SECONDS_SINCE_BASE_YEAR: a time stamp; what it times is a guess; sorts before _SET_ROUTE_IN_GPS_SLOT_ENABLED (6EE1)"
}
```

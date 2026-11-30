---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ACTIVE_UNTIL_TIME

```c
// 0xF93F240A8AF21800
void _SET_VEHICLE_ACTIVE_UNTIL_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91970",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ACTIVE_UNTIL_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, game time): if id != 0, 141224220(id, 0, 0, time, 1, 1) on the lock-guarded table 147bd6148 (cooldown-like, shares code with _SET_COOLDOWN_EXPIRY_TIME); story scripts pass GET_GAME_TIMER()+20000 after 0x2FD5/0x664F"
}
```

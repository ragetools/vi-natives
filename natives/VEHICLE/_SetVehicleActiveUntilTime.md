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
 "estimate_evidence": "confidence:low: (id, game time) -> 144a9f7d0: if id != 0, 141224220(id, 0, 0, time, 1, 1) on the lock 147bd6148 table keyed id<<16; story scripts call it after 0x2FD5 and 0x664F with the same id (read from a GUID record via 0x0D46664DF32F38CB) and GET_GAME_TIMER()+delay; sorts in SET_VEHICLE_ACTIVE_FOR_PED_NAVIGATION..SET_VEHICLE_AI_CAN_USE_EXCLUSIVE_SEATS"
}
```

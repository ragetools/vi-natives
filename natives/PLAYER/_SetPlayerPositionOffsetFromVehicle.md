---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_POSITION_OFFSET_FROM_VEHICLE

```c
// 0x653DF80E741CFB2E
BOOL _SET_PLAYER_POSITION_OFFSET_FROM_VEHICLE(int p0, Entity p1, Vector3 p2, float p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04508180",
 "calls": 6,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "PLAYER::_SET_PLAYER_POSITION_OFFSET_FROM_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,vehicle,vec3,float,float) -> bool via FUN_1445105a0 (Ghidra I/O error, unread); keysbossplanedinnerdate passes (player, plane, (0,-6,8), 0, 0)"
}
```
